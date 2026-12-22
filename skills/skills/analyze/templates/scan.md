# Project scan: <project>

<YYYY-MM-DD> · concept bundle `<version and hash>` · consent `<level>` · repositories: <list>

## Summary

<3–5 lines: what kind of project this is, and the strongest signals for the adaptation.>

## A. Shape

| Item | Finding | Label | Evidence |
|---|---|---|---|
| Layout and size | | | |
| Languages and build | | | |
| Components and deployables | | | |
| Related repositories | | | |
| Representative flow and coverage, if relevant | | | |

## B. Change process

| Item | Finding | Label | Evidence |
|---|---|---|---|
| PR/MR and issue templates | | | |
| CODEOWNERS and contributing rules | | | |
| Commit conventions and ticket keys | | | |
| Release mechanics | | | |
| Required reviews and branch protection | | | |

## C. CI/CD and environments

| Item | Finding | Label | Evidence |
|---|---|---|---|
| Pipelines and triggers | | | |
| Environments and approval gates | | | |
| Deployment mechanism | | | |
| Feature flags | | | |

## D. Tests

| Item | Finding | Label | Evidence |
|---|---|---|---|
| Suites by type (rough counts) | | | |
| Where and when they run | | | |
| Health signals | | | |
| Test data | | | |
| Test timing pattern (alongside / after review / after deployment) | | | |

## E. Docs and architecture

| Item | Finding | Label | Evidence |
|---|---|---|---|
| README and docs | | | |
| Architecture picture (date, owner) | | | |
| ADRs and decisions | | | |
| API specs and contracts | | | |
| Catalog, runbooks | | | |

## F. Change categories in play

| Category (07) | What exists here | Label | Evidence |
|---|---|---|---|
| 2a Rebuild | | | |
| 2b Dependency update | | | |
| 2c Vulnerability fix | | | |
| 3/4 Defects and urgent fixes | | | |
| 6 Configuration and infrastructure | | | |
| 8 Data and schema migration | | | |

## G. AI setup today

| Item | Finding | Label | Evidence |
|---|---|---|---|
| Effective agent instructions, scope and imports | | | |
| Agent settings, skills, hooks | | | |
| Spec tooling (OpenSpec: config, specs, open and archived changes, version) | | | |
| MCP configuration | | | |
| AI in CI (review, testing) | | | |
| Agent config covered by owners or review | | | |
| AI co-authorship in history (lower bound) | | | |
| Agentic platform and method files | | | |

## H. Security and data hygiene

| Item | Finding | Label | Evidence |
|---|---|---|---|
| Secret scanning | | | |
| Committed secrets or env files (location only) | | | |
| Real data in fixtures or dumps (location only) | | | |
| Text addressed to AI agents | | | |

## I. Merging and enforcement settings

| Item | Finding | Label | Evidence |
|---|---|---|---|
| Required reviews and checks on the default branch | | | |
| Automatic merge (allowed; used by which bots or agents) | | | |
| Whether AI approvals count and a person must accept this revision | | | |
| Agent accounts as authors; whether the requester can approve | | | |
| Agent configuration covered by owners, push rules or rulesets | | | |

## Signals for the adaptation

- <fact> → <concept element, file › section> (<label>)

## Questions for the interview

| # | Question | Informs |
|---|---|---|

## Not seen

- <what wasn't accessible or wasn't checked, and why>

## Changes

- <YYYY-MM-DD> · first version
