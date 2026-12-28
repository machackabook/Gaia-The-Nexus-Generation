#!/usr/bin/env python3
"""GAIA Gradle repository-authentication policy and proof verifier."""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit

SCHEMA = "gaia.gradle-auth-proof.v1"
GRADLE_SUFFIXES = {".gradle", ".kts"}
SKIP_DIRS = {".git", ".gradle", "build", "node_modules", ".venv", "venv"}
SECRET_ASSIGNMENT = re.compile(
    r"""(?im)^\s*(?:[A-Za-z0-9_.-]*(?:username|password|token|secret|api[_-]?key)[A-Za-z0-9_.-]*)\s*=\s*(['"])(.*?)\1\s*(?:#.*)?$"""
)
URL_WITH_USERINFO = re.compile(r"https?://[^/\s:@]+:[^/@\s]+@[^\s]+", re.I)
HTTP_URL = re.compile(r"""http://[^\s"'<>]+""", re.I)
CREDENTIALS_BLOCK = re.compile(r"\bcredentials\s*(?:\(|\{)", re.I)
AUTH_BLOCK = re.compile(r"\bauthentication\s*\{[\s\S]{0,3000}?\b(?:register|create)\s*\(", re.I)
SHA256 = re.compile(r"^[0-9a-f]{64}$")


def gradle_files(root: Path) -> list[Path]:
    found = []
    for current, directories, filenames in os.walk(root):
        directories[:] = [name for name in directories if name not in SKIP_DIRS]
        base = Path(current)
        for name in filenames:
            if name.endswith(".gradle") or name.endswith(".gradle.kts") or name == "gradle.properties":
                found.append(base / name)
    return sorted(found)


def is_placeholder(value: str) -> bool:
    value = value.strip().lower()
    return (
        not value
        or value.startswith(("${", "$", "<", "your_", "example", "changeme", "replace_me"))
        or value in {"null", "none", "false", "true"}
    )


def static_findings(root: Path, files: list[Path]) -> list[str]:
    findings: list[str] = []
    for path in files:
        try:
            source = path.read_text(encoding="utf-8", errors="replace")
        except OSError as exc:
            findings.append(f"UNREADABLE:{path.relative_to(root)}:{type(exc).__name__}")
            continue
        rel = path.relative_to(root).as_posix()
        for match in SECRET_ASSIGNMENT.finditer(source):
            if not is_placeholder(match.group(2)):
                findings.append(f"POSSIBLE_LITERAL_SECRET:{rel}:line-{source.count(chr(10), 0, match.start()) + 1}")
        for match in URL_WITH_USERINFO.finditer(source):
            findings.append(f"CREDENTIALS_IN_URL:{rel}:line-{source.count(chr(10), 0, match.start()) + 1}")
        for match in HTTP_URL.finditer(source):
            raw = match.group(0).rstrip(").,;]")
            host = urlsplit(raw).hostname or ""
            if host.lower() not in {"localhost", "127.0.0.1", "::1"}:
                findings.append(f"INSECURE_HTTP_REPOSITORY_URL:{rel}:line-{source.count(chr(10), 0, match.start()) + 1}")
        if CREDENTIALS_BLOCK.search(source) and not AUTH_BLOCK.search(source):
            findings.append(f"CREDENTIALS_WITHOUT_EXPLICIT_AUTHENTICATION_CONTAINER:{rel}")
    return findings


def validate_runtime_proof(path: Path) -> tuple[bool, list[str], dict | None]:
    if not path.is_file():
        return False, ["RUNTIME_PROOF_MISSING"], None
    try:
        proof = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return False, [f"RUNTIME_PROOF_UNREADABLE:{type(exc).__name__}"], None
    issues = []
    if proof.get("schema") != SCHEMA:
        issues.append("RUNTIME_PROOF_SCHEMA_MISMATCH")
    if proof.get("state") != "PASS":
        issues.append("RUNTIME_PROOF_STATE_NOT_PASS")
    repositories = proof.get("repositories")
    if not isinstance(repositories, list) or not repositories:
        issues.append("RUNTIME_PROOF_HAS_NO_REPOSITORIES")
    else:
        for index, item in enumerate(repositories):
            if not isinstance(item, dict):
                issues.append(f"RUNTIME_PROOF_REPOSITORY_{index}_INVALID")
                continue
            url = item.get("repository_url", "")
            parsed = urlsplit(url) if isinstance(url, str) else None
            if not parsed or parsed.scheme != "https" or not parsed.hostname or parsed.username or parsed.password:
                issues.append(f"RUNTIME_PROOF_REPOSITORY_{index}_URL_INVALID")
            if not item.get("repository") or not item.get("authentication") or not item.get("resolved_artifact"):
                issues.append(f"RUNTIME_PROOF_REPOSITORY_{index}_IDENTITY_INCOMPLETE")
            if not SHA256.fullmatch(str(item.get("resolved_artifact_sha256", ""))):
                issues.append(f"RUNTIME_PROOF_REPOSITORY_{index}_DIGEST_INVALID")
    def has_secret_key(value):
        if isinstance(value, dict):
            for key, nested in value.items():
                if re.search(r"(password|authorization|access[_-]?token|refresh[_-]?token|client[_-]?secret|api[_-]?key)", str(key), re.I):
                    return True
                if has_secret_key(nested):
                    return True
        elif isinstance(value, list):
            return any(has_secret_key(item) for item in value)
        return False

    if has_secret_key(proof):
        issues.append("RUNTIME_PROOF_MAY_CONTAIN_SECRET_MATERIAL")
    return not issues, issues, proof


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".")
    parser.add_argument("--evidence-path", default="build/gaia-auth/verification-receipt.json")
    parser.add_argument("--proof-path", default="build/gaia-auth/authentication-proof.json")
    parser.add_argument("--require-runtime-proof", action="store_true")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    evidence_path = (root / args.evidence_path).resolve()
    proof_path = (root / args.proof_path).resolve()
    files = gradle_files(root)
    now = datetime.now(timezone.utc).isoformat()
    if not files:
        receipt = {
            "schema": "gaia.gradle-auth-verification-receipt.v1",
            "generated_at_utc": now,
            "applicability": "NOT_APPLICABLE",
            "state": "NOT_APPLICABLE",
            "passed": True,
            "promotion_eligible_for_this_gate": True,
            "reason": "No Gradle build or Gradle properties were found; no authenticated Gradle resolution is claimed.",
            "files_scanned": [],
            "findings": [],
        }
    else:
        findings = static_findings(root, files)
        proof_ok, proof_issues, proof = validate_runtime_proof(proof_path)
        issues = findings + ([] if proof_ok else proof_issues)
        state = "FAIL" if findings or (args.require_runtime_proof and not proof_ok) else ("PASS" if proof_ok else "STATIC_ONLY")
        receipt = {
            "schema": "gaia.gradle-auth-verification-receipt.v1",
            "generated_at_utc": now,
            "applicability": "APPLICABLE",
            "state": state,
            "passed": state in {"PASS", "STATIC_ONLY"},
            "promotion_eligible_for_this_gate": state == "PASS",
            "files_scanned": [p.relative_to(root).as_posix() for p in files],
            "static_findings": findings,
            "runtime_proof_state": "PASS" if proof_ok else "MISSING_OR_INVALID",
            "runtime_proof_issues": proof_issues,
            "runtime_repository_count": len(proof.get("repositories", [])) if proof_ok and proof else 0,
            "findings": issues,
        }
    evidence_path.parent.mkdir(parents=True, exist_ok=True)
    evidence_path.write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(receipt, indent=2, sort_keys=True))
    if receipt["state"] == "FAIL":
        return 1
    if args.require_runtime_proof and receipt["state"] == "STATIC_ONLY":
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
