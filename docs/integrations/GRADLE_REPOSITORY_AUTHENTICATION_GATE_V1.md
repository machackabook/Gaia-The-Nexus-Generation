# GAIA Gradle Repository Authentication Gate v1

**Contract:** `gaia.gradle-repository-authentication.v1`  
**Gradle reference:** 9.2.1 `org.gradle.api.artifacts.repositories.AuthenticationContainer`  
**Pipeline owner:** NEXUS orchestration; ADAM admission; GitHub Actions and GAIASWINDOW execution receipts  
**Status:** implementation contract and static verifier. A real authenticated resolution is not claimed until a project-specific probe task emits a valid proof receipt.

## Purpose

Treat repository authentication as a dependency-supply-chain trust boundary. Authentication configuration must be explicit, credentials must remain outside source control, and dependency resolution must produce independently inspectable evidence before an artifact is eligible for promotion.

## AuthenticationContainer lifecycle

The Gradle 9.2.1 container operations have distinct lifecycle semantics:

| API | Gate interpretation |
|---|---|
| `register(name, type)` | Preferred lazy registration. The authentication object is created when required. |
| `named(name)` | Lazy named lookup; does not eagerly realize the object. |
| `create(name, type)` | Eager creation; use only when immediate realization is intentional. |
| `maybeCreate(name, type)` | Eager conditional creation or retrieval. |
| `getByName(name)` | Eager lookup; fails if the name is absent. |
| `containerWithType(type)` | Typed view for the requested authentication subtype. |

Use lazy registration for ordinary repository declarations. Do not use eager creation merely to make configuration appear initialized.

## Kotlin DSL pattern

This is a configuration pattern, not a live repository credential or a claim that this Python-first repository currently contains a Gradle build:

```kotlin
import org.gradle.authentication.http.BasicAuthentication
import org.gradle.api.credentials.PasswordCredentials

repositories {
    maven {
        name = "gaiaInternal"
        url = uri(providers.gradleProperty("gaiaRepoUrl").get())

        // Gradle resolves gaiaInternalUsername and gaiaInternalPassword
        // from protected Gradle properties / ORG_GRADLE_PROJECT_* variables.
        credentials(PasswordCredentials::class)

        authentication {
            register("basic", BasicAuthentication::class.java)
        }
    }
}
```

Supply these values through the CI secret store or an untracked user-level `~/.gradle/gradle.properties` file:

- `gaiaRepoUrl`
- `gaiaInternalUsername`
- `gaiaInternalPassword`

Never place real values in a committed build file, wrapper file, job envelope, log, or evidence receipt. Use HTTPS for remote artifact repositories. Do not embed credentials in repository URLs.

## Required proof receipt

A Gradle project must provide a project-owned task selected by the protected GitHub Actions variable `GAIA_GRADLE_AUTH_PROBE_TASK`. The task must perform a real authenticated artifact resolution against each protected repository in scope and write:

`build/gaia-auth/authentication-proof.json`

Required JSON shape:

```json
{
  "schema": "gaia.gradle-auth-proof.v1",
  "state": "PASS",
  "repositories": [
    {
      "repository": "gaiaInternal",
      "repository_url": "https://artifacts.example.invalid/releases",
      "authentication": "basic",
      "resolved_artifact": "group:artifact:version",
      "resolved_artifact_sha256": "64 lowercase hexadecimal characters"
    }
  ]
}
```

The example host and coordinates are placeholders. A production receipt must contain actual repository identity and an artifact actually resolved by the probe. It must never contain usernames, passwords, tokens, authorization headers, or credential-bearing URLs.

## Pipeline placement

```text
NEXUS_INIT
  -> SOURCE_AND_POLICY_SCAN
  -> GRADLE_AUTHENTICATION_CONFIGURATION
  -> AUTHENTICATED_DEPENDENCY_RESOLUTION
  -> BUILD_AND_TEST
  -> PROVENANCE_RECEIPT
  -> ADAM_PROOF_GATES
  -> PROMOTION_ELIGIBILITY
```

- Static policy failure blocks the pipeline.
- A Gradle project without a runtime proof receipt is `STATIC_ONLY` and is not promotion-eligible.
- A valid runtime proof is necessary but not sufficient: build tests, provenance checks, independent ADAM validation, and release policy still apply.
- A repository with no Gradle build is reported as `NOT_APPLICABLE`; it is not falsely reported as a passing authenticated Gradle resolution.
- Retries create new receipts. They do not overwrite earlier evidence.

## GitHub Actions integration

The workflow `.github/workflows/gaia-gradle-authentication-gate.yml` runs on pushes, pull requests, and manual dispatch. If a Gradle project is present, it requires the Gradle wrapper and `GAIA_GRADLE_AUTH_PROBE_TASK`, executes that task, validates the resulting proof, and uploads the receipt. CI secrets are passed only through environment variables.

Configure:
- Repository variable: `GAIA_GRADLE_AUTH_PROBE_TASK` — exact Gradle task path that performs authenticated resolution.
- Repository secrets, only when needed: `GAIA_MAVEN_REPOSITORY_USER`, `GAIA_MAVEN_REPOSITORY_PASSWORD`.
- The Gradle project task maps secrets to its named Gradle properties without printing them.

## GAIASWINDOW host integration

Run `scripts/gaia-host-verifier.cmd` from the repository root on Windows; `scripts/gaia-host-verifier.ps1` is the PowerShell alternative. Both invoke the shared policy verifier, optionally execute the configured authenticated-resolution task, and write a local host receipt. The host receipt is machine-local evidence and must not be committed or uploaded with public artifacts unless reviewed and sanitized.

## Evidence and promotion rules

The evidence chain is:

`repository + commit + workflow run + task result + resolved artifact digest + proof receipt`.

NEXUS coordinates execution. ADAM independently checks the evidence and applies Observe → Propose → Validate → Promote. A workflow green check alone does not prove that credentials were valid or that a private artifact was resolved. Do not promote on a static-only result.
