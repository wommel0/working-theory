<!-- Working Theory document template 0.2.0 · for proof-qed · from Proof v0.1.0, 01-flow.md › QED (acceptance includes the way out), 07-change-categories.md › 6. Configuration and infrastructure, 8. Data and schema migration. For changes with runtime reach. Short changes can use the Working's Decision section instead. The decision line is written by the decision owner. -->

# Rollout and acceptance: <change id>

## Accepted version

Revision or deployment: [ ] · Checks covering it: [CI run, review rounds, test runs, approvals: links]

If validation ran before acceptance in a test branch or environment: [where it ran, the protected delivery merge or promotion, and the candidate it covers]

Changed after a check? [no / yes: … → revisited: …]

## Rollout

- Order across components: [1. provider accepts both fields · 2. consumers switch · 3. old field removed in a later change]
- Flag: [name] · approved audience or stages: [staff → 10% → all] · checks required before activation: […]. Widening beyond the approved audience needs a fresh decision.
- Schedule and who carries it out: […]

## Observation

- Shows it works: [metric, log line, dashboard]
- Shows trouble: [error rate, alert, support signal]
- Who watches, who can halt rollout in the author’s absence, and until when: […]

## Back-out

- How to undo: [revert and redeploy / flag off / configuration rollback]
- Operator and authority: [role and incident policy or release approval covering the action and target]
- Limits: [mixed-version compatibility, tested rollback after new writes, and irreversible effects]
- Irreversible steps accepted by: [role], with recovery path [restore from backup at cost …]

## Decision

[accepted / needed first: …] — [decision owner], [date]

Production approval: [independent approver, owner with the solo setting or other authorized alternative, policy and validity, covered artifact, environment and approval link / pending before release / no production release]
