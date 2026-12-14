<!-- Working Theory document template 0.1.0 · for proof-context-map (the finished map is read by proof-kickoff and proof-review) · from Proof v0.1.0, 02-context-window.md › Getting oriented in a large solution, Keeping the architecture picture useful. Aim for one page of pointers. [adjust] -->

# Component map: <solution>

Owner: <role or team> · Last checked: <YYYY-MM-DD> · Change by PR, like any change

What each component does, how they connect, and where to look next. A short page of pointers for people and agents. Details live behind the links.

## Components

| Component | Purpose | Lives in | Owner | Provides | Consumes | Deployed and configured in | Docs |
|---|---|---|---|---|---|---|---|
| <billing-service> | <one line> | <repo/path> | <team> | <API, events> | <APIs, topics, DBs> | <GitOps path, IaC, env> | <links> |

## How they connect

<Trace a typical request or job to its outcome. Link the contracts, configuration and checks that establish the connections. Mark any unverified step and where to check it.>

## Deliberate decisions

- <decision> — <why> (<link to ADR or discussion>)

## Assumptions

What the design relies on but nothing enforces. Reviewers check changes against these; a change that breaks one is a finding.

- <assumption> — <what breaks if it stops holding> (<how to check>)

## Outside our control

Systems others operate that set limits for ours.

| System | Operated by (contact) | Limit that matters here | How to check or change it |
|---|---|---|---|

## Environments

| Environment | Purpose | Shared with | Notes |
|---|---|---|---|

## Context gaps found in reviews

| Date | What was missing | Found in | Added here |
|---|---|---|---|
