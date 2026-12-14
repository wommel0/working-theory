[← Example](../README.md)

# HUB-530: New connector for the claims system

<!-- Example Working: a new connector (napkin profile) with its registration in `registry` and its deployment in `hub-deploy` (both rigorous), graded high because it adds a write action. It shows an exploration handed over, a registration in a core component as part of the scope, and a check closed by a person. Fictional. -->

ID: HUB-530 · PRs conn-claims#1, registry#212, hub-deploy#374 · Category: feature · Status: accepted
Components: conn-claims, registry, hub-deploy, router, kit-python · Owner: Yusuf · Updated: 2026-11-20
Developer: Yusuf · Automated step: none · Decision owner: Yusuf for the connector, Omar for registration, Priya for deployment configuration · AI tools/models: builder model A, reviewer model C

## Intent
Customer service wants its support assistant, an AI agent, to look up and open damage claims (product owner's request). In the exploration `2026-11-claims-assistant`, two support staff used a prototype for a week: they used search and create, never update. Still open: whether creating claims through an agent saves time on live cases.

A new connector `conn-claims` with two actions: `search_claims` (read) and `create_claim` (write, in the caller's name). It is registered in `registry` for the customer-service tenant only.

Test intent: the support assistant can search and open claims through the hub; other tenants don't see the actions; a claim is created in the caller's name.

## Scope
- In scope: `conn-claims` on `kit-python` 2.3; its registration and action permissions in `registry`; its deployment under `hub-deploy/connectors/conn-claims`
- Affected components: `registry` (a new registration, a configuration change); `router` (enforces the new permissions; no change); the claims system (a new API client; operated by the customer-service IT team)
- Out of scope / must not change: other tenants; update or delete actions

- Agreed (Yusuf; Omar for the registration) — `create_claim` acts with the caller's exchanged token, not a service account: claims show who opened them, and the claims system's own permissions apply.
- Agreed (product owner) — no update action yet: the exploration showed no need, and it would widen what agents can change.

## Current state
Approved for the customer-service tenant. Yusuf monitors unexpected claim creation and error rates. On-call can remove the registration. Already opened claims need separate reconciliation.

- Next (Yusuf) — add the claims system's API owner to the map's "Outside our control"; pending in its gap log.
- Next (Priya) — the first scripted AI check for this connector, once T2 in `test-isolated` is decided and the namespace exists.
- Proposed — an update action, if support asks for it (HUB-536); the product owner decides.

## Evidence

### Review
- Round 1 · Reviewed revision: conn-claims d81c40…, registry 66ab2e…
  Required reviewers: model C · pass
  Main findings: non-blocking, confirmed — no limit on `create_claim`, so a looping agent could open many claims
  Handling: limited creation to 10 per user per hour in 0f3e91. Model C confirmed the fix and passed on 0f3e91 and 66ab2e.
  Context: level 1 for the connector, level 2 for the registration · Considered: conn-claims (full), the `registry` schema and tenant configuration, the router's permission check, the component map · Not available: the claims system's permission model
  Required context checks: the claims system applies the caller's permissions to `create` · Tom, with the customer-service IT team's API docs and a test user · confirmed on 19 Nov
  Unplanned impact: none
- Scope check: `conn-claims`, `registry`, `hub-deploy/connectors/conn-claims`; as in Scope
- Protected deployment change · Yusuf prepared the connector overlay `9c741a` in hub-deploy#374. Priya, who owns deployment configuration, reviewed it independently of the author. She checked the rendered Kustomize diff and verified that only the new connector was added and its image matched the build of `0f3e91`. Model C reviewed the overlay against the connector and registry revisions and passed.

### Testing
- Test plan: New: unit tests; a permission test in `dev` (the customer-service tenant sees the actions, another tenant doesn't) · Manual / AI-assisted: a claim created through the hub with a test user, checked by Yusuf · Regression of affected components: registry version-skew suite and hub smoke test
- Test runs:
  1. 19 Nov · CI · Unit tests on conn-claims `0f3e91` and registry `66ab2e` passed. The registry version-skew suite passed against the images deployed in `dev` with the current and previous minor of each kit.
  2. 20 Nov · `dev` with hub-deploy `9c741a`, conn-claims `0f3e91` and registry `66ab2e` · Ran: permission test, smoke test, manual check · Result: pass
- Not tested / known gaps: load; the claims system's own rate limits. A scripted AI check (an agent as a hub client) waits for `test-isolated`, since the shared `dev` stays at T1.

## Decision
Review conclusion (Tom):
- What changes for users or systems: the support assistant can search and open claims, in the caller's name
- Within stated scope: yes
- Main remaining risk or open point: an agent creating claims by mistake; limited to 10 per user per hour
- Record checked against the change: read the token handling in `create_claim` and the tenant entry in `registry`

Rollout and back-out: deploy the connector, then the registration for the customer-service tenant · observed through calls and errors per action on the `AUDIT` dashboards · undone by removing the registration, effective within 10 s; the connector can stay deployed

Expected checks: unit tests, registry version-skew suite, permission test, smoke test, AI review, human review and independent deployment owner review · all passed for the revisions below

Grade: high · a new write action reaching a company system · human review by Tom

Decision and owner: accepted · Yusuf (connector), Omar (registration), Priya (deployment configuration)

Accepted revision or deployment: conn-claims 0f3e91, registry 66ab2e, hub-deploy 9c741a · Date: 20 Nov

Before production: as a new connector, approved one by one with its registration (settings › Production policy). Priya, independent of the author, approved deployment #640 of the connector using overlay 9c741a and #641 of the registration for the customer-service tenant.
