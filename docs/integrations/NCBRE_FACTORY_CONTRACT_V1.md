# NEXUS NCBRE ↔ Gaia Factory Contract v1

**Status:** scheduling contract; no remote worker execution is implied.

Gaia Factory may schedule bounded NCBRE jobs using the factory loop:

**Intent → Plan → Compute → Build → Verify → Package → Deliver**

## Job envelope

A scheduled job should identify:
- job/correlation ID and schema version;
- exact Bitcoin network and template identity;
- algorithm and target;
- bounded non-overlapping nonce interval;
- worker capability requirements and resource ceilings;
- expiry/cancellation policy;
- checkpoint and receipt references;
- expected result schema.

## Result envelope

The result must distinguish:
- work observed;
- interval allocated;
- interval completed;
- candidate found;
- candidate independently verified;
- complete block assembled;
- node submission response;
- active-chain inclusion;
- reward evidence.

Only the exact observed state may be reported. A scheduler acknowledgment is not proof that a worker ran; a candidate nonce is not a block; a node response is not reward evidence.

## Promotion and safety

Factory orchestration may schedule and collect evidence. It may not bypass NCBRE's network guard, target verification, operator submission gate, or ADAM promotion rules. Credentials remain in the worker's secret store, never in job envelopes.

## Build dependency trust boundary

Any Gradle-based NCBRE adapter, sidecar, or build component must satisfy the [GAIA Gradle Repository Authentication Gate v1](GRADLE_REPOSITORY_AUTHENTICATION_GATE_V1.md). Authentication material stays in the worker/CI secret store and never enters job or result envelopes. A successful dependency-resolution proof is separate from Bitcoin work verification, network submission, active-chain inclusion, and ADAM promotion evidence.
