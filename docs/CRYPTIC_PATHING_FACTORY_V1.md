# CRYPTIC Pathing & Feature Integration — Gaia Factory

**Manifest:** `factory/cryptic-universal-mining-v1.json`  
**Source:** https://github.com/machackabook/Gaia-The-Nexus-Generation/blob/enhancement/cryptic-universal-mining-factory-v1-20261203/factory/cryptic-universal-mining-v1.json

| Feature | Manifest field | Path | Integration |
|---|---|---|---|
| Domain routing | `domains` | factory manifest | Declares six discovery lanes |
| Job orchestration | `job_lifecycle` | same | Register → authorize → plan → discover → normalize → append → correlate → propose → test → ADAM validate → promote → telemetry |
| Bounded work | `defaults` | same | Local-first, read-only, record limits, timeout, cancellation and checkpoints |
| Preservation | `preservation` | same | Retains duplicate observations, divergent branches and failed attempts |
| Proof gating | `gates` | same | Observe, Propose, Validate, Promote |
| Cross-project pathing | `dependencies` | same | Names canonical discovery, UI, ADAM and receipt repositories |

## Source links

- Discovery engine: https://github.com/Azazeleous/CRYPTIC/blob/enhancement/universal-mining-v1-20261203/src/mining/universal.py
- Dashboard: https://github.com/machackabook/Cryptic/tree/enhancement/universal-mining-dashboard-v1-20261203/modules
- ADAM: https://github.com/machackabook/Project-NexusCryptic/tree/enhancement/universal-mining-adam-v1-20261203/ADAM_CORE
- Sentinel: https://github.com/machackabook/NEXUS-SENTINEL-LEDGER/tree/enhancement/universal-mining-receipts-v1-20261203/schemas

## Runtime status

This is a factory integration contract, not an active worker scheduler. A scheduler must bind actual job functions and emit execution receipts before this manifest can be considered operational.