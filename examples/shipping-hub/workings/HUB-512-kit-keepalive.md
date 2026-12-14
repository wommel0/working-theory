[← Example](../README.md)

# HUB-512: Keep long calls alive behind the gateway

<!-- Example Working: a kit change on the rigorous profile, graded high. It shows a change across three kits, a context gap closed by a person, and knowledge promoted to the map and an ADR. Fictional. -->

ID: HUB-512 · PRs kit-ts#231, kit-python#118, kit-java#97, kit-contract#24 · Category: feature · Status: accepted
Components: kit-ts, kit-python, kit-java, kit-contract, router · Owner: Tom · Updated: 2026-11-27
Developer: Tom · Automated step: none · Decision owner: Omar (kit owner; Tom made the change) · AI tools/models: builder model A; reviewers model C (stronger), model D (other family)

## Intent
Calls that run longer than 60 s fail for users behind the corporate gateway (support tickets CS-188, CS-191). The gateway cuts a response stream that carries no data for 60 s. Long-running actions, such as the end-of-day manifest export in `conn-manifests`, need the stream kept alive.

Test intent: a 3-minute call completes behind a 60 s idle timeout, in all three kits; calls under 20 s are unchanged.

While a call runs, all three kits send a progress event (a heartbeat event for clients that didn't ask for progress) every 20 s. The router already forwards these, so clients see progress and the gateway sees data. Connectors get it by upgrading their kit. Calls under 20 s don't change.

## Scope
- In scope: the keepalive in `kit-ts`, `kit-python`, `kit-java`; the interval as a kit setting (default 20 s); the section "Long-running calls" in `CONTRACT.md`; a conformance test
- Affected components: `router` (forwards events; no change); the corporate gateway (its idle timeout; not ours); connectors (adopt by upgrading)
- Out of scope / must not change: the message format on RabbitMQ; action results; calls under 20 s

- Agreed (Omar and Tom; Lena for the router) — progress events, not transport-level keepalive comments: the kit contract already defines them, and the router forwards them unchanged; keepalive comments would need a router change.
- Agreed (Omar and Tom) — a 20 s interval: a third of the gateway's 60 s, with margin for broker and router latency.
- Agreed (Omar and Tom) — one release for all three kits: no connector should depend on the language it is written in.

## Current state
Kits 2.4.0 released. On-call can halt upgrades if gateway timeout errors rise.

- Next (Tom) — track the canaries `conn-manifests` and `conn-notices` in HUB-521 and record the results. After a clean week, route remaining upgrades to connector owners for individual acceptance. The new heartbeat changes client-visible behavior, so [auto:conn-deps](../theory-settings.md#autoconn-deps) cannot merge these upgrades.
- Proposed (review round 2) — make the interval configurable per action (HUB-520); Omar decides.
- Done at QED — the gateway limit added to the map's "Outside our control" and its gap log; ADR-004 "Keepalive by progress event"

## Evidence

### Review
- Round 1 · Reviewed revision: kit-ts 5b1e9c…, kit-python 9a07d2…, kit-java c3d2a8…
  Required reviewers: model C · fail
  Main findings: R1-1 blocking, confirmed — clients that don't ask for progress get no events, so their streams still time out (router `forwardProgress`, quoted; Tom reproduced it in `dev`)
  Handling: fixed in round 2 with a heartbeat event when the client didn't ask for progress. The conformance test covers both paths.
  Context: level 2 · Considered: the three kits @ the reviewed revisions, router @ 41f9e0 (event forwarding), `CONTRACT.md` draft, component map with "Outside our control" · Not available: the gateway's configuration
  Required context checks: the gateway's idle timeout for streams on `/v1/calls` · Priya, with the network team · confirmed 60 s on 26 Nov in `#network`
  Unplanned impact: none
- Round 2 · Reviewed revision: kit-ts 8e44b1…, kit-python 2f10c7…, kit-java 7a6b03…, kit-contract b41d72…
  Required reviewers: model C · pass; model D · pass
  Main findings: non-blocking — make the interval configurable per action
  Handling: deferred (HUB-520)
- Protected changes in kit-contract#24 · Omar independently reviewed Tom’s edits to the long-call contract and both conformance cases at `b41d72`.
- Scope check: the three kits, `CONTRACT.md`, the conformance suite; nothing outside Scope

### Testing
- Test plan: New: conformance test `long_call_keeps_stream_alive`, behind a proxy with a 60 s idle timeout in CI · Changed: none · Retired: none · Manual / AI-assisted: one long call through the real gateway · Regression of affected components: version-skew suite (new kits against the deployed router; the previous kit minor unchanged)
- Test runs:
  1. 26 Nov · CI, all three kits on the round 2 revisions with kit-contract `b41d72` · Ran: unit, conformance, version-skew · Result: pass
  2. 27 Nov · `dev`, `conn-manifests` on the new `kit-python` (2f10c7…) · Ran: a 3-minute manifest export through the corporate gateway · Result: pass
- Not tested / known gaps: clients other than the two the team supports

## Decision
Review conclusion (Omar):
- What changes for users or systems: long calls no longer break behind the gateway, once a connector upgrades
- Within stated scope: yes
- Main remaining risk or open point: other clients may treat heartbeat events differently
- Record checked against the change: read the Java timer and the conformance test

Rollout and back-out: release all three kits as 2.4.0 · the canaries `conn-manifests` and `conn-notices` first, the rest after a clean week and individual acceptance · observed through gateway timeout errors on `/v1/calls` · undone by connectors pinning 2.3.x; nothing to undo in the router

Expected checks: unit, conformance and version-skew suites in all three kits, both AI reviewers, human review including protected changes · all ran on the round 2 revisions and passed · none missing

Grade: high · a contract change in all kits · human review by Omar

Decision and owner: accepted · Omar

Accepted revision or deployment: kit-ts 8e44b1…, kit-python 2f10c7…, kit-java 7a6b03… released as 2.4.0 with kit-contract b41d72… · Date: 27 Nov

Before production: Kit releases don't deploy; the canary upgrades went out in the weekly connector batch approved by Lena, deployments #652 and #653
