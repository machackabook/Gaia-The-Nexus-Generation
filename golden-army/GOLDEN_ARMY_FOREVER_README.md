# Golden Army Eternal / Forever Engine

## v3.0
Run one segment:
`python3 GoldenArmy_Eternal_Runtime_v3_Forever.py --segments 1 --root ./runtime`

Run continuously:
`python3 GoldenArmy_Eternal_Runtime_v3_Forever.py --segments -1 --root ./runtime`

The runtime maintains checkpoints, event history, segment hashes, manifests, and a bounded active set.

## Registry
`python3 NEXUS_COMMAND_REGISTRY_v2.py register --id CMD-GA-FE-001 --name GoldenArmyForeverEngine --version 3.0 --type runtime-engine --source GoldenArmy_Eternal_Runtime_v3_Forever.py --evidence L2_EXECUTABLE`

Audit:
`python3 NEXUS_COMMAND_REGISTRY_v2.py audit .`

Freeze:
`python3 NEXUS_COMMAND_REGISTRY_v2.py freeze`

> “Forever” means indefinite logical continuity under finite storage policy; it does not mean infinite physical storage.

See [the public system status index](INDEX.md) and [copyright/provenance notice](COPYRIGHT_AND_PROVENANCE.md).