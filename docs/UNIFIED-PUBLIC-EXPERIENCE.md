# Unified Public Project Experience

**Target:** GAIA — The Nexus Generation  
**Build:** 1.0.0  
**Prepared:** 2026-12-26  
**Branch:** \`feat/unified-public-project-hub-v1\`

## Purpose

Provide one public navigation and capability map across GAIA, NEXUS, Nexus_Core, Golden Atlas Forge, CRYPTIC, AXS, and the existing public entry surfaces. This is an additive presentation layer; it does not combine repository histories or move private runtime components into public source.

## Canonical responsibilities

- **GAIA:** factory architecture and runtime/control-plane model.
- **NEXUS:** snapshot core and integration target.
- **Golden Atlas Forge:** independently versioned peer engine.
- **Nexus_Core:** core runtime adapters, Drive federation, gateway/bridge, provider interfaces and mobile smoke projects.
- **ADAM:** Observe → Propose → Validate → Promote evidence and promotion gates.
- **CRYPTIC / NCBRE:** mathematical, mining and Bitcoin work-verification contracts; live worker status must be checked separately.
- **Memory Fabric / ANIMA:** project continuity and provenance model; not represented as a separate deployed public service.
- **AXS:** browser topology and local evidence UI; its public console is read-only.

## Dynamic behavior

The page loads \`projects.json\` and then reads public GitHub repository metadata and the latest commit through the unauthenticated GitHub REST API. It displays repository name, default branch, last push, stars/forks, and latest commit date. It does not infer runtime health from those values.

## Evidence rules

1. Source publication is not deployment.
2. A merged contract is not proof of a connected provider or worker.
3. A CI result is tied to its exact run and commit.
4. Runtime verification requires a direct health check and an execution receipt for the exact capability.
5. Production promotion remains gated by ADAM and explicit approval.
6. Private credentials, customer data, private endpoints and enclave contents remain excluded.

## Publication

The Pages workflow validates the JSON registry on pull requests. Deployment runs only from \`main\`; merging this branch is not itself proof of a successful Pages deployment. Confirm the resulting Pages URL, TLS, assets and browser runtime before marking the public surface as passing.
