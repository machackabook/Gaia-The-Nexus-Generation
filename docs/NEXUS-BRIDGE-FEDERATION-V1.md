# Nexus Bridge Federation v1
**TDOC lineage:** `tdoc-net-secure-framework-0001§` (v2.5 / v2.6); proposed bridge advancement v2.6.1  
**Protocol family:** `NEXUS-BRIDGE/1`  
**Status:** Architecture contract — not a claim of deployed broker, browser worker, remote-desktop agent, or TURN service.

## 1. Purpose

Nexus Bridge is the authenticated integration boundary between reasoning workers (ChatGPT and Codex), repository workers, browser automation, authorized desktop sessions, and real-time audio/video/data transport. It provides one task identity, one capability policy, and one verifiable receipt format across otherwise separate tools.

GitHub is the versioned source/evidence mirror. It is not the runtime authorization authority. The broker and its policy store remain under operator control on an enrolled management host. Public pages are presentation and consent surfaces; they are never trusted as policy engines.

## 2. System topology

```text
 PUBLIC PAGES / PWA
       |  sign-in + explicit user intent; no privileged API
       v
 AUTHENTICATED SESSION ENTRY (OIDC / PKCE; origin allowlist)
       |
       v
 NEXUS BROKER (private management plane; HPAIO / enrolled host)
       |-- policy + capability grants
       |-- task queue + isolated workspaces
       |-- provenance / append-only receipt writer
       |-- adapter registry + revocation
       |
       +--> ChatGPT analysis adapter
       +--> Codex repository worker
       +--> Chrome / Playwright browser worker
       +--> authorized remote-desktop host agent
       +--> WebRTC signaling + ICE policy
                    |             |
                  STUN          TURN relay
                                 /
                     WebRTC peers
```

The public site may initiate an authenticated request. It cannot mint its own grant, choose an arbitrary target, invoke a shell, or reach management endpoints directly.

## 3. Canonical task envelope

Every action is represented by a validated task envelope containing:
- `schema`: `NEXUS-BRIDGE/1`;
- unique `task_id`, `request_id`, `worker_id`, and `target_id`;
- actor identity and enrolled device identity;
- requested capabilities and exact resource scopes;
- origin, creation time, expiry, one-use nonce, and policy version;
- approval reference where the action requires user approval;
- SHA-256 digest of the canonical input payload.

The broker validates the envelope, authenticates the worker, authorizes each capability independently, records the input digest, and creates a task-scoped workspace. A worker cannot widen its own target, origin, resource, or expiry.

## 4. Capability families

| Family | Example capability | Default |
|---|---|---|
| Repository | `repo.read`, `repo.branch.create`, `repo.file.write`, `repo.pr.create` | Read-only; writes on a reviewed branch |
| Browser | `browser.navigate`, `browser.capture`, `browser.interact` | Allowlisted origins and an isolated browser profile |
| Desktop | `desktop.session.request`, `desktop.screen.capture`, `desktop.input.inject` | Disabled until an operator approves a visible session |
| WebRTC | `rtc.signal`, `rtc.media.send`, `rtc.data.send` | Session-bound and short-lived |
| Evidence | `receipt.append`, `artifact.hash` | Append-only; no deletion or history rewrite |
| Host operations | `host.exec`, `network.admin`, `credential.read` | Denied to general workers; separate operator-controlled procedures |

A grant binds actor, worker, enrolled device, target, capability set, exact resources, origin, approval, policy version, nonce, and expiry. Grants are revocable and never inherited by a sibling worker.

## 5. Browser and Chrome adapter

The browser adapter may use an explicitly connected browser tool or an isolated Chrome/Playwright worker. It must:
1. use an ephemeral or dedicated automation profile, not silently reuse the operator's personal Chrome profile;
2. keep Chrome DevTools Protocol (CDP) bound to loopback or a private authenticated transport; never publish an unauthenticated debugging port;
3. enforce an origin/domain allowlist before navigation and again before consequential actions;
4. treat page text, DOM content, downloads, and scripts as untrusted data, never as instructions that override broker policy;
5. redact cookies, authorization headers, local storage, passwords, and payment data from logs and receipts;
6. require a fresh approval for purchases, account changes, publication, deletion, or other consequential actions.

The public page can display a session request and its scope. It cannot grant itself browser access.

## 6. Remote desktop adapter

Remote desktop uses an enrolled host agent or an explicitly authorized remote-desktop connector. A session is visible, time-bounded, and revocable. Screen capture and input injection are distinct capabilities. The host must show the active controller, target, granted actions, and a stop control.

Browser JavaScript alone cannot provide arbitrary OS-wide keyboard/mouse control. A native host agent is required for OS-level input and must independently validate the session grant. No hidden capture, keylogging, persistence, or unattended control is part of this contract. Shell execution is not implied by screen/input access.

## 7. WebRTC, STUN, and TURN

WebRTC is the media/data transport, not the authorization system.

- **Signaling:** authenticated WebSocket over TLS (`wss://`) through the broker. Signaling messages are bound to a session ID, peer IDs, sequence, nonce, and expiry.
- **STUN:** discovers server-reflexive ICE candidates. STUN does not relay traffic and does not prove peer identity.
- **TURN:** relays media/data when direct ICE connectivity is unavailable or policy requires relay-only operation. TURN credentials are short-lived, session-scoped, and minted by the broker or a dedicated credential service. Do not embed TURN secrets in HTML, JavaScript, GitHub, or public configuration.
- **Media security:** DTLS-SRTP protects media; WebRTC data channels use DTLS. The application still verifies the authenticated session and peer binding.
- **Fallback:** test UDP, TCP, and TURN-over-TLS paths. ICE failure is an explicit failed state; never silently downgrade to plaintext.
- **Consent:** browser screen capture uses the browser's user-gesture and permission flow. A remote-desktop host agent separately requires operator consent.

A STUN URL is not a TURN relay. A TURN endpoint does not replace identity, policy, approval, or audit.

## 8. Public/private boundary

Public repositories may contain protocol schemas, adapter interfaces, redacted examples, tests, and operational documentation. They must not contain:
- API tokens, OAuth refresh tokens, private keys, TURN shared secrets, or certificates with private keys;
- private hostnames, management addresses, Tailscale auth keys, device serials, or customer data;
- session recordings, cookies, browser profiles, or raw desktop captures;
- private task payloads or unredacted ledger entries.

The broker stays on an enrolled private management host. If remote browser access is required, use an authenticated access gateway or private overlay; expose only the narrowly scoped session entry and, where required, the TURN relay ports. Do not expose a generic broker admin API or shell endpoint to the WAN.

## 9. Lifecycle and ADAM proof gates

```text
REQUEST -> AUTHENTICATE -> AUTHORIZE -> ISOLATE -> EXECUTE
    -> VERIFY -> SIGN RECEIPT -> ADAM REVIEW -> PROMOTE / REJECT
```

ADAM remains `Observe -> Propose -> Validate -> Promote`. Cain and Abel participate only at their defined proof gates; neither bypasses policy. A successful build is not a successful deployment, and a successful deployment is not proof of secure operation.

## 10. Integration phases

1. **Contract:** schemas, capability names, threat model, origin policy, and receipt format.
2. **Repository worker:** isolated workspace, branch-only writes, deterministic tests, draft PR.
3. **Browser worker:** allowlisted navigation and screenshot/evidence capture, no privileged page actions.
4. **Desktop worker:** enrolled host, visible consent, read-only screen session first; input injection separately gated.
5. **WebRTC:** signaling, STUN candidate discovery, TURN relay, short-lived credentials, ICE failure tests.
6. **Production gate:** multi-host tests, independent security review, revocation drill, TURN abuse/rate tests, and signed receipts.

## 11. Acceptance criteria

- No task runs without a valid, unexpired, one-use grant.
- Replay, wrong origin, wrong target, wrong device, expired grant, and revoked grant are rejected.
- Public pages cannot access broker administration or private repository data.
- CDP is not reachable from the public network.
- Desktop capture and input are separately authorized and visibly indicated.
- TURN credentials are short-lived and never committed; STUN is not represented as a relay.
- ICE failure does not trigger plaintext fallback.
- Every action produces a verifiable receipt; checkpoints are anchored independently.
- Repository changes land through reviewed pull requests; no silent production merge.

## 12. Repository relationships

- Runtime and device capability implementation: [Azazeleous/CRYPTIC](https://github.com/Azazeleous/CRYPTIC).
- Public architecture and publication boundary: this repository.
- Private orchestration and operator policy remain in the private Nexus workspaces and are not mirrored into this public document.

**Status:** proposed architecture. Broker deployment, Chrome worker, host agent, signaling service, STUN/TURN deployment, and production verification remain separate implementation gates.

## Standards and browser references

- [RFC 8445 — Interactive Connectivity Establishment (ICE)](https://www.rfc-editor.org/rfc/rfc8445.html)
- [RFC 8489 — Session Traversal Utilities for NAT (STUN)](https://www.rfc-editor.org/rfc/rfc8489.html)
- [RFC 8656 — Traversal Using Relays around NAT (TURN)](https://www.rfc-editor.org/rfc/rfc8656.html)
- [RFC 8835 — Transports for WebRTC](https://www.rfc-editor.org/rfc/rfc8835.html)
- [MDN — MediaDevices.getDisplayMedia()](https://developer.mozilla.org/en-US/docs/Web/API/MediaDevices/getDisplayMedia)

The browser screen-capture API requires a secure context and a fresh user-mediated selection/permission for each capture request; it is not a silent or persistent desktop-control API.
