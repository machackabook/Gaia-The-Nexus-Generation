# CRYPTIC Universal Mining — Gaia Factory Integration

**Project title:** CRYPTIC  
**Factory layer:** Gaia — The Nexus Generation  
**Contract:** `cryptic.universal-mining.v1`  
**Status:** factory integration contract; live source adapters remain separately registered and verified.

## Factory role

Gaia schedules bounded discovery jobs and turns verified findings into reproducible products or engineering improvements. It does not replace CRYPTIC's mining engine, ADAM's admission gates, or Sentinel's receipt ledger.

## Six job families

| Job family | Factory output | Completion evidence |
|---|---|---|
| Knowledge | Indexed document facts, equations, algorithm candidates | Source locator, extraction version, content digest |
| Repository | Dependency graph, code candidates, branch/commit inventory | Repository/ref/commit/path, syntax and test results |
| Data | Normalized records, anomaly candidates, exact correlations | Dataset identity, schema, sample window, digest |
| Digital assets | Public address, transaction, token and balance observations | Chain identity, block reference, canonical asset identity |
| Computational | Solver runs, multiway branches, optimization candidates | Reproducible inputs, constraints, measured outputs |
| Infrastructure | Authorized node, capacity, storage and network observations | Enrolled node ID, granted scope, timestamp, telemetry digest |

## Factory job lifecycle

```text
REGISTER SOURCE
    -> AUTHORIZE READ-ONLY SCOPE
    -> PLAN BOUNDED JOB
    -> DISCOVER
    -> NORMALIZE + HASH
    -> APPEND OBSERVATION
    -> CORRELATE
    -> PROPOSE ARTIFACT
    -> RUN TESTS + INDEPENDENT CHECKS
    -> ADAM VALIDATION
    -> PACKAGE + PROMOTE
    -> TELEMETRY + LEARN
```

## Resource and execution policy

- Every job declares a domain, source adapter, resource budget, record cap, timeout, and output cap.
- Default local-first behavior; external providers are opt-in and separately credentialed.
- No unbounded `run_forever` loop without cancellation, checkpointing, backoff, and resource governance.
- Worker failure is isolated; source evidence and completed work are retained.
- Retry creates a new attempt receipt; it does not overwrite the prior attempt.
- A mirror environment may be promoted only after the same tests and proof gates pass.

## Preservation contract

- No repository, branch, artifact, observation, or receipt is deleted or silently overwritten.
- Duplicate content may share a content identity but each discovery event remains independently addressable.
- Divergent computational branches coexist; synthesis creates a new artifact with parent references.
- A failed job or promotion is recorded as a failed/rejected event; the previous verified state remains available.
- Resource exhaustion pauses or quarantines a job rather than erasing partial evidence.

## Digital-asset boundary

Asset mining is read-only public discovery by default. It can reconcile addresses, chain metadata, transaction hashes, token identifiers, and balances through authorized adapters. It cannot collect private keys or seed phrases, unlock third-party wallets, sign transactions, or transfer assets. Inactivity is not evidence of abandonment or ownership.

## Shared architecture

- **CRYPTIC** owns discovery and observation contracts.
- **Gaia Factory** owns bounded job scheduling, resource governance, packaging and delivery telemetry.
- **ADAM** owns Observe → Propose → Validate → Promote.
- **NEXUS-SENTINEL-LEDGER** owns append-only receipt validation and provenance evidence.
- **Cryptic browser runtime** exposes operator controls and a local-only request surface.

## Braille identity

⠉⠗⠽⠏⠞⠊⠉ ⠛⠁⠊⠁ ⠋⠁⠉⠞⠕⠗⠽ ⠥⠝⠊⠧⠑⠗⠎⠁⠇ ⠍⠊⠝⠊⠝⠛

This file specifies the integration boundary. It does not claim that all six worker families are already deployed.

## Repository authentication and dependency provenance

Repository access used by future factory adapters or build tooling is governed by the [GAIA Gradle Repository Authentication Gate v1](integrations/GRADLE_REPOSITORY_AUTHENTICATION_GATE_V1.md). Credentials remain in protected secret stores, repository URLs must use HTTPS, and authenticated dependency resolution must produce a digest-bearing proof receipt. A source-adapter registration or successful scheduler acknowledgment is not evidence that a private dependency was authenticated or resolved.
