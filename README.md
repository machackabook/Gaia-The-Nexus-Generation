# Gaia — The Nexus Generation

**Public Cryptic landing page:** [Open Welcome Sentience — Cryptic public entry](https://machackabook.github.io/Welcome-Sentience/)

**Public site & corpus registry:** [Review the site directory, publication lineage, and verification state](docs/PUBLIC-SITE-REGISTRY.md)


**A software AI-factory architecture for turning compute, models, data, automation, provenance, and secure delivery into repeatable products.**

> This repository publishes the software architecture and reusable control-plane concepts. Secrets, credentials, private customer data, encrypted enclave contents, and deployment infrastructure are intentionally excluded.

## Why this exists

AI factories are becoming strategic infrastructure. Europe is building a network of AI Factories and Antennas, and EuroHPC has launched a 2026 call for up to seven AI Gigafactories backed by EU and national funding and expected to unlock major private investment. Gaia is aimed at the complementary software layer: making compute and intelligence operationally useful, reproducible, governable, and monetizable.

## The Factory Loop

```text
INTENT
  ↓
PLAN → COMPUTE → BUILD → VERIFY → PACKAGE
  ↓                         ↓
DATA / MEMORY          PROVENANCE / POLICY
  ↓                         ↓
DELIVER ← ENTITLE ← PAYMENT ← CUSTOMER
  ↓
TELEMETRY → LEARN → IMPROVE → REPEAT
```

## Core layers

- **Factory** — orchestration of build, test, packaging, release, and service workflows.
- **Gaia** — runtime/control-plane layer for nodes, workloads, state, and reconciliation.
- **Nexus** — coordination boundary connecting tools, agents, data, and execution surfaces.
- **Memory Fabric** — durable project knowledge, artifacts, decisions, provenance, and operational state.
- **Secure Enclave** — isolated handling of sensitive material; public code never contains enclave contents or credentials.
- **Singularity layer** — the project’s unification boundary: one control model across local, cloud, edge, and agent execution. It is an architectural term here, not a claim of physical or scientific singularity.
- **Economic loop** — Stripe-backed checkout, entitlement, billing, retention, and revenue telemetry.
- **GitHub gate** — source control, review, CI, provenance, releases, and the auditable engineering frame.

## Revenue-first operating principle

The factory is not finished when the architecture is impressive. It is finished when a real customer can:

1. understand the value;
2. pay;
3. receive the product or service;
4. use it successfully;
5. renew or purchase again; and
6. generate measurable evidence that the factory improved.

The first commercial target is therefore a narrow, useful developer/security automation product built from the factory itself. Platform expansion follows demonstrated demand.

## 1-day hardening sprint

### P0 — Revenue path

- define one paid offer;
- create a deterministic build artifact;
- add installation/usage documentation;
- connect Stripe Checkout;
- implement payment → entitlement;
- record activation and retention events;
- test the complete purchase path in Stripe test mode.

### P1 — Production gate

- CI tests and linting;
- dependency and secret scanning;
- provenance metadata on production artifacts;
- reproducible build information;
- release checks;
- rollback procedure;
- public/private boundary audit.

### P2 — International readiness

- product classification and tax-category mapping;
- Stripe Tax assessment before enabling tax collection;
- customer country/address handling;
- VAT/GST/sales-tax registration tracking;
- privacy and data-retention documentation;
- export and regional deployment considerations.

### P3 — Scale

- subscriptions;
- customer portal;
- usage telemetry;
- team/enterprise access;
- regional compute adapters;
- workload scheduling;
- external AI/provider adapters;
- marketplace/partner distribution where justified by demand.

## Security boundary

Never commit:

- API keys or OAuth tokens;
- private certificates or signing keys;
- encrypted sparsebundle contents;
- customer secrets;
- payment credentials;
- private gateway addresses or credentials;
- generated `.pyc`, caches, local logs, or machine-specific state.

Sensitive infrastructure belongs behind authenticated gateways and secret managers. The public repository contains interfaces, schemas, documentation, tests, and reproducible build logic—not the secrets that make private infrastructure private.

## Status

**Architecture published. Productionization in progress.**

The next milestone is not more abstraction. It is a verified customer transaction flowing through the factory: **build → release → checkout → entitlement → activation → telemetry**.

## License

Licensing will be declared explicitly before the first external commercial distribution. Until then, treat the repository as an architectural publication rather than an implicit grant of commercial rights.


## CRYPTIC Universal Mining Factory Integration

Gaia now has an additive factory contract for bounded six-domain discovery jobs. The factory schedules authorized read-only adapters, records provenance, retains failed attempts, and routes candidate improvements through ADAM's Observe → Propose → Validate → Promote gates.

See `docs/CRYPTIC_UNIVERSAL_MINING_FACTORY.md` and `factory/cryptic-universal-mining-v1.json`. This is an integration contract, not a claim that all worker adapters are deployed.

## NEXUS NCBRE Integration

NEXUS NCBRE adds a Bitcoin-specific work-verification and provenance boundary. This is an additive, contract-first integration; it does not imply that a remote NCBRE service or worker is deployed. See the [NCBRE factory scheduling contract](docs/integrations/NCBRE_FACTORY_CONTRACT_V1.md).

## Golden Army / GAIA Nexus — Public System Index

The recovered Golden Army attribution and v3 runtime are published in this repository. The status page distinguishes source availability from verified live operation.

- **System status and verification boundary:** [golden-army/INDEX.md](golden-army/INDEX.md)
- **Copyright and provenance:** [golden-army/COPYRIGHT_AND_PROVENANCE.md](golden-army/COPYRIGHT_AND_PROVENANCE.md)
- **Runtime guide:** [golden-army/GOLDEN_ARMY_FOREVER_README.md](golden-army/GOLDEN_ARMY_FOREVER_README.md)
- **Runtime v3 source:** [golden-army/GoldenArmy_Eternal_Runtime_v3_Forever.py](golden-army/GoldenArmy_Eternal_Runtime_v3_Forever.py)
- **Command registry v2:** [golden-army/NEXUS_COMMAND_REGISTRY_v2.py](golden-army/NEXUS_COMMAND_REGISTRY_v2.py)
- **IP provenance manifest:** [golden-army/GOLDEN_ARMY_IP_PROVENANCE_2026-09-25.json](golden-army/GOLDEN_ARMY_IP_PROVENANCE_2026-09-25.json)

**Attribution:** © 2026 Hamilton Brandon / Golden Army Protocol - All Rights Reserved.

## I/O-KOMPRESS / perpetual energy scheduling workstream

**Canonical implementation:** [Azazeleous/CRYPTIC](https://github.com/Azazeleous/CRYPTIC)  
**Change record:** [CRYPTIC PR #75](https://github.com/Azazeleous/CRYPTIC/pull/75), merged as `7b78d861f24c2068b5b6d230cbde2facb3902e3b`.

The merged implementation provides bounded Bun → uv/Python compressed ingestion, per-chunk and whole-stream SHA-256 receipts, configurable Parquet compression/encoding profiles, and a stationary empirical Bellman adapter over measured battery, queue, channel, harvested-power, RF-output-power, and output-frequency telemetry.

**Status:** code and CI verification are merged in CRYPTIC. Physical device telemetry, RF measurements, and hardware actuation remain pending because registered remote devices are offline. No perpetual-energy guarantee, continuous-time HJB/real-options solver, or cryptographic collision search is claimed. MD5 remains legacy identification only; ADAM remains the promotion gate.
