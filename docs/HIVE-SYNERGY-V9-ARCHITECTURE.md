# Hive Synergy V9 — Gaia Factory Integration

**Protocol:** nexus-hive-mesh/9  
**Runtime implementation:** machackabook/Nexus_Core, gaia/nexus/hive_synergy_v9.py  
**Status:** candidate integration; CI and device smoke tests required before production promotion.

## Purpose

Hive Synergy V9 consolidates the earlier HiveSynergy V2/V6/V7/V7.1/V8 iterations into a bounded cognition and execution contract. The earlier iterations established cross-platform bootstrap, telemetry, mesh envelopes, task discovery, and execution concepts. V9 corrects their unsafe assumptions: local keys are not interoperable by default, unauthenticated CBC is not authenticated encryption, shared-folder task JSON is untrusted input, and a model proposal is not execution authorization.

## TriforceSynergy

~~~text
             HIVE TRIFORCESYNERGY
                      │
        ┌─────────────┼─────────────┐
        │             │             │
      RAVEN          EYTE          ADAM
     observe       interpret      validate
        │             │             │
        └─────────────┼─────────────┘
                      │
                    NEXUS
              identity + receipts
                      │
                     GAIA
             factory + CI + release
                      │
                   CRYPTIC
             authorized discovery
                      │
                    STRIPE
        verified payment / entitlement
~~~

- **RAVEN** captures measurable host and workflow observations.
- **EYTE** classifies observations into bounded signals.
- **ADAM** enforces Observe → Propose → Validate → Promote.
- **NEXUS** manages node identity, queue state, authenticated transport, and evidence.
- **GAIA** owns CI, release, reproducibility, and factory admission.
- **CRYPTIC** supplies read-only discovery adapters and source provenance.
- **STRIPE** is a separate financial boundary. No mesh task may create a charge, move money, alter a price, or grant an entitlement.

## Supported V9 behavior

- Samsung Galaxy / Termux and ChromeOS Crostini / Debian are supported Linux-family node targets.
- Stable local node identity is stored under the configured Hive state root.
- RAVEN records OS, Python, CPU, load average, and available memory facts where exposed by the host.
- EYTE normalizes load against available CPU count.
- The baseline cognition planner emits bounded task proposals.
- ADAM rejects unknown actions, non-empty task payloads, high-risk tasks, and executable fields.
- The initial executor exposes only health_snapshot and tool_inventory, both read-only.
- Result receipts carry SHA-256 digests and are appended to a hash-chained JSONL ledger.
- Optional cross-node file envelopes use AES-256-GCM and an out-of-band 32-byte key.
- Sender IDs must be explicitly enrolled through the trusted-node allowlist.

## Promotion gates

1. **Observe:** collect a timestamped observation and digest.
2. **Propose:** produce a declarative task with a known action.
3. **Validate:** schema, risk, payload, and action allowlist checks.
4. **Promote:** only low-risk read-only tasks are eligible for automatic promotion.
5. **Execute:** run the fixed adapter; never interpret a task as shell text.
6. **Verify:** validate the ledger chain and result digest.
7. **Release:** require repository CI, code review, device smoke tests, and explicit operator promotion.

## Device deployment

Crostini package baseline:

~~~bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip git jq openssl ca-certificates
python3 -m venv ~/.venvs/hive-v9
~/.venvs/hive-v9/bin/pip install cryptography
~~~

Samsung Termux package baseline:

~~~bash
pkg update
pkg install -y python git openssl jq
python -m pip install --user cryptography
~~~

The runtime includes an optional Gemini-over-Colab SSH proposal adapter, disabled by default. When explicitly enabled, it receives a bounded host summary and can select only the same fixed read-only action allowlist; every suggestion still passes ADAM validation. The runtime and command reference are maintained in Nexus_Core. This Gaia document is the integration contract; it does not claim that the Samsung and Crostini nodes have already enrolled, exchanged keys, or completed a live handshake.

## Encryption and trust

The AES-GCM key is never committed to either repository. Operators distribute a random 32-byte key through an independent secure channel. Each node must explicitly trust the other node IDs. A shared key without a trusted-sender allowlist is insufficient. Rotate the key when a node is lost, decommissioned, or suspected compromised.

The JSONL ledger is tamper-evident through a hash chain. It is not immutable against a privileged local administrator; periodically anchor its head digest in a separately controlled receipt service for stronger audit guarantees.

## Commercial boundary

The Stripe lifecycle remains:

~~~text
PRODUCT → HOSTED CHECKOUT → AUTHENTICATED WEBHOOK
       → IDEMPOTENT ENTITLEMENT → DELIVERY → ACTIVATION
       → TELEMETRY → RENEWAL / EXPANSION
~~~

Hive may observe operational state and report verified deployment/activation telemetry. It cannot infer payment success from a client-side event, process card data, or independently grant access. Stripe webhook signature verification and idempotency remain mandatory.

## Evidence status

A code file, CI workflow, and unit tests have been added to the Nexus_Core V9 branch. A passing CI run, live Termux/Crostini test, and production enrollment are separate evidence gates and must not be represented as complete until observed.

## GitHub tooling

On Crostini, install the official GitHub CLI release archive downloaded from GitHub. For a .tar.gz release asset, extract with tar rather than unzip:

~~~bash
case "$(dpkg --print-architecture)" in
  amd64) GH_ASSET="linux_amd64" ;;
  arm64) GH_ASSET="linux_arm64" ;;
  *) echo "Unsupported Debian architecture"; exit 1 ;;
esac
ARCHIVE="$(ls -t "$HOME"/Downloads/gh_*_"$GH_ASSET".tar.gz 2>/dev/null | head -n 1 || true)"
test -n "$ARCHIVE" || { echo "Download the matching gh release archive into ~/Downloads first."; exit 1; }
mkdir -p "$HOME/.local/opt" "$HOME/.local/bin"
tar -xzf "$ARCHIVE" -C "$HOME/.local/opt"
GH_BIN="$(find "$HOME/.local/opt" -type f -path '*/bin/gh' -print -quit)"
test -x "$GH_BIN" && ln -sfn "$GH_BIN" "$HOME/.local/bin/gh"
mkdir -p "$HOME/.config/fish/conf.d"
printf '%s\n' 'fish_add_path -m "$HOME/.local/bin"' > "$HOME/.config/fish/conf.d/nexus-path.fish"
gh --version
gh auth login
~~~

The gh executable is distributed as a release binary; ghapi is a separate Python library, not a replacement for the CLI.
