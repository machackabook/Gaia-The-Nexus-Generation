# Golden Army / GAIA Nexus — Public System Index

**© 2026 Hamilton Brandon / Golden Army Protocol - All Rights Reserved**  
Project: The Nexus Generation: GaiaSSoul  
Series: The Nexus of Gaia  
IP ID: `137451921129154222|040592|433855274`

> This index reports repository evidence, not an assertion that an always-on service is currently running.

## Published components

| Component | Version | Repository evidence | Operational status |
|---|---:|---|---|
| Golden Army Eternal / Forever Runtime | 3.0 | Source published in this repository | Source present; live execution not independently demonstrated by this publication |
| NEXUS Command Registry | 2.0 | Source published in this repository | CLI source present; end-to-end audit not yet demonstrated here |
| Copyright & Provenance | Current recovered attribution | Published | Attribution and lineage record available |
| IP Provenance Manifest | v1 schema / 2026-09-25 record | Published | Manifest records v1, v2, v3 lineage; older source bytes are not included in this public snapshot |

## Runtime architecture

`intent → render segment → SHA-256 → append ledger → write manifest → checkpoint → bounded archive`

The v3 runtime source implements:
- resumable checkpoint state;
- segment rendering through Pillow and FFmpeg;
- SHA-256 segment digests;
- append-only JSONL event and segment records;
- per-segment JSON manifests;
- bounded active storage with archival rotation.

## Run

From the `golden-army/` directory:

```bash
python3 -m pip install Pillow
# FFmpeg must also be installed and available on PATH.
python3 GoldenArmy_Eternal_Runtime_v3_Forever.py --segments 1 --root ./runtime
```

For a continuous run, use `--segments -1`. Stop with Ctrl-C; the runtime handles SIGINT and persists its last committed checkpoint.

## Verify source and registry

```bash
python3 -m py_compile GoldenArmy_Eternal_Runtime_v3_Forever.py NEXUS_COMMAND_REGISTRY_v2.py
python3 NEXUS_COMMAND_REGISTRY_v2.py audit .
python3 NEXUS_COMMAND_REGISTRY_v2.py freeze
```

The audit command reports source files not registered in the selected registry; it is an audit aid, not a claim that every source is already registered.

## Version and provenance lineage

The provenance record identifies:
- v1: `GoldenArmy_Eternal_Runtime_v1.py`
- v2: `GoldenArmy_Eternal_Runtime_v2_Immersive.py`
- v3: `GoldenArmy_Eternal_Runtime_v3_Forever.py`
- registry v1: `GAIA_NEXUS_IP_PROVENANCE_REGISTRY_v1.json`
- registry v2: `NEXUS_COMMAND_REGISTRY_v2.py`

The current publication contains the v3 runtime and v2 registry source. The v1/v2 engine source files are recorded as lineage in the manifest but are not represented as files in this public snapshot.

## Verification boundary

- **Verified from GitHub:** source and provenance records exist in the private source repository; this public branch stages the corresponding v3 runtime, v2 registry, attribution document, and manifest.
- **Not claimed:** successful execution on a production host, continuous daemon operation, deployment, external distribution, formal legal registration, or legal determination of ownership.
- **Promotion rule:** mark the runtime operational only after a reproducible run, output/ledger hash check, resume test, and independent review receipt are attached.

## Primary references

- [Copyright & Provenance](COPYRIGHT_AND_PROVENANCE.md)
- [Runtime guide](GOLDEN_ARMY_FOREVER_README.md)
- [v3 runtime source](GoldenArmy_Eternal_Runtime_v3_Forever.py)
- [NEXUS command registry](NEXUS_COMMAND_REGISTRY_v2.py)
- [IP provenance manifest](GOLDEN_ARMY_IP_PROVENANCE_2026-09-25.json)
