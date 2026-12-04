# GAIA — Phase X Genesis Reconciliation

**Status:** Proposed integration baseline  
**Revision:** 1.0.0  
**Branch:** `phase-x/genesis-reconciliation-20261204`  
**Mode:** AUDIT-FIRST / GATED-EVOLUTION

## Repository role

This repository remains the GAIA factory architecture and public project boundary. Its existing factory contract remains the source for job lifecycle, domain list, preservation rules and ADAM gates.

The current `factory/cryptic-universal-mining-v1.json` declares:
- six domains: knowledge, repository, data, digital asset, computational and infrastructure;
- bounded read-only discovery defaults;
- explicit timeouts, cancellation and checkpointing;
- retained failed attempts and divergent branches;
- Observe → Propose → Validate → Promote gates.

Those declarations are architecture contracts; they do not establish that every listed worker or dependency is deployed.

## Phase X relationships

- `machackabook/NEXUS`: integration control plane.
- `Azazeleous/The-Golden-Atlas-Forge`: canonical bounded candidate-discovery and provenance engine.
- `machackabook/Nexus_Core`: core runtime adapters and federation.
- This repository: factory orchestration contract, public architecture and product-facing boundary.

Existing dependency references in the factory JSON are preserved. This document does not silently replace the currently declared discovery, operator UI, admission or receipt dependencies.

## Automation repair boundary

The existing Repository Advancement workflow performs report generation and attempts to commit/push evidence from its `inspect` job before downstream jobs run. The most recent observed run failed in `inspect`; downstream jobs were skipped. Retrieved logs did not expose the failed command, so the root cause remains UNKNOWN.

Phase X adds a separate read-only verification workflow. It deliberately does not commit to `main`, push generated reports, or change the existing advancement workflow. Once the new workflow produces a successful receipt, the old workflow can be repaired with a known failure rather than a guessed fix.

## Acceptance criteria

- [ ] Factory JSON parses and required preservation/gate fields are present.
- [ ] Required public docs exist.
- [ ] Phase X verification workflow succeeds on the isolated branch and PR.
- [ ] Existing advancement workflow failure is diagnosed from actual logs.
- [ ] Runtime adapters are inventoried separately from architecture declarations.
- [ ] Human approval precedes any production promotion.

No destructive changes, credential operations, mining execution, or deployment are authorized here.
