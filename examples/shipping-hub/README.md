# Example: Working Theory for a central shipping hub

This example shows how a five-person team applies [Proof](../../theory/proof/README.md) to a shipping hub that connects the company's shops, support tools and AI assistants to carriers and internal systems. Names, numbers and tooling are illustrative.

New contributors can [follow a manifest export](project.md). For the team's decisions, start with the settings and the three changes below.

| File | What it shows | In the project |
|---|---|---|
| [project.md](project.md) | A new contributor follows a long manifest export through the hub using the available records | `hub-docs/working-theory/project.md` |
| [theory-settings.md](theory-settings.md) | Profiles, roles, grades, automation and data rules | `hub-docs/working-theory/theory-settings.md` |
| [component-map.md](component-map.md) | The map reviewers and agents start from, with decisions, assumptions, and limits set by others | `hub-docs/architecture/component-map.md` |
| [Changes](workings/) | a [kit change](workings/HUB-512-kit-keepalive.md), a [new connector](workings/HUB-530-conn-claims.md), an [automated update that dropped out](workings/conn-notices-88-auto-update.md) | `docs/changes/` |

This team deliberately requires AI review and an independent production approver. Those are local decisions. Individuals still choose how to plan, build and ask for help. The five sections give the team the same starting point for a handover regardless of those choices.

## The project

| Group | Components | When something goes wrong |
|---|---|---|
| **Core** | `auth` (authentication and token exchange), `router` (the entry every client talks to), `registry` (connectors, action permissions per tenant, routing) | The whole hub is down or insecure |
| **Infrastructure** | RabbitMQ (calls and events between router and connectors), the GitOps repository `hub-deploy` | Many or all connectors are affected |
| **Kits** | `kit-ts`, `kit-python`, `kit-java`: how a connector joins the hub (auth handshake, registration, messaging, health) | Nothing at once; every connector that upgrades inherits the change |
| **Connectors** | About 20, one per carrier or company system (`conn-claims`, `conn-notices`, …), each deployed on its own | Usually only that connector's users |

Outside the team's control are the corporate internet gateway, the identity provider, and the Kubernetes cluster. They set limits the hub has to live with ([component map](component-map.md#outside-our-control)).

**The team:** five developers who also run and support the hub, and a product owner. Knowledge sits with the people who built each part: Lena knows auth and the router, Omar the kits and the registry, Priya RabbitMQ and deployment. So the adaptation has to be cheap to run, and it has to move knowledge out of heads.

## Three kinds of risk

"Central" and "independent" describe only one kind of risk. Each group is high on a different one, and that decides what its changes need.

| | Runtime blast radius | Contract reach | Exposure |
|---|---|---|---|
| **Core, infrastructure** | **High:** an error takes the hub down | High: everything uses their interfaces | High: auth and routing decide who reaches what |
| **Kits** | Low: nothing runs the change until a connector upgrades | **High:** every connector that upgrades inherits it, in three languages that must stay in step | Medium: Kits handle tokens and messages |
| **Connectors** | Low: a connector fails alone | Low: nothing builds on a connector | **Varies:** a connector with write actions or personal data opens a carrier or company system to every client |

So a connector isn't low risk by being independent. A new connector, or an action that writes or reaches personal data, is a security decision, even though it can't take the hub down. This is what "grade by reach, from evidence" means in practice ([risk per change](../../theory/proof/05-profiles.md#risk-per-change)).

## Profiles and grades

The team uses [Rigorous for shared components and Napkin for connectors](theory-settings.md#profile). The [grade](theory-settings.md#risk-grades) comes from the actual change. For example, [adding claims support](workings/HUB-530-conn-claims.md) required independent review because it introduced a write action and changed tenant registration.

## How each kind of change runs

| Change | Category | Usual grade | Context the review needs | Way out |
|---|---|---|---|---|
| Bounded fix inside a connector | Feature or defect | Low | Level 1, plus the kit docs and the map | Redeploy the previous image |
| New connector, or an action that writes or reaches personal data | Feature, often after a short [Sketch](../../theory/sketch/README.md) with its users | High | Level 1 for the connector; level 2 for its registration in `registry`, which is part of the scope | Remove the registration |
| Kit change | Feature, across all three kits | High if the contract changes, else medium | Level 2: all three kits, the contract, router and auth source, the map and its limits | Release a fix; connectors keep the previous minor |
| Router, auth, registry | Feature, defect, configuration | High | Level 2; level 3 in `dev` for integration behavior | Staged rollout; config rollback |
| RabbitMQ version or queue configuration | Configuration and infrastructure | High | Level 2, with the Kustomize diff as evidence | Staged; reverted through GitOps |
| Dependency update, rebuild | Rebuild, dependency update | Low if the actual effects and evidence support it | As the step defines | Previous image or version |
| Exposure at the corporate gateway | Not the team's change: a request to the network team | — | The map's [Outside our control](component-map.md#outside-our-control) | The network team's process |

Two project rules come out of this table:

- **A kit change lands in all three kits, or the plan says why not.** The plan names all three as affected components. A shared conformance suite is the judge. The AI can port a change between languages, but the contract decides what is right.
- **Compatibility is checked against what is deployed.** A new kit runs against the deployed router, and the oldest supported kit runs against a new router. The settings name the supported versions: the current and the previous minor.

## Automated steps for a team of five

The [protected merge job](theory-settings.md#automated-steps) verifies the candidate and the evidence required for its class. Connector dependency updates need a passing AI review. Unchanged-source rebuilds rely on input, scan and test evidence. Production still requires [separate approval](theory-settings.md#production-policy).

Two changes show why the job hands work back to people. A [dependency update](workings/conn-notices-88-auto-update.md) changed how links render. The [kit release](workings/HUB-512-kit-keepalive.md#current-state) introduced heartbeat events. A successful canary week would show how the release behaved in production, but the behavior change still requires individual acceptance.

## Getting knowledge out of heads

The team's largest risk isn't one change. It's that the reasons behind the hub live with three people. The records help only if they also build lasting knowledge, so the adaptation does five things:

1. **Seed the map in one week.** For each component, the AI drafts the entry from code and configuration (`proof-context-map`). Then a colleague who doesn't own it interviews the owner for about an hour: decisions, assumptions, limits, and "what would surprise a newcomer?". The colleague writes it up; the owner corrects it. If a non-owner can write it, others can read it.
2. **Write the kit contract down.** Use the TypeScript implementation as a starting point. Record shared behavior for authentication, registration, RabbitMQ queues, health and error mapping in `kit-contract/CONTRACT.md`. Check each kit against the conformance suite.
3. **Record what the team doesn't operate.** Gateway timeouts and size limits, token lifetimes at the identity provider, cluster quotas: each with its owner and how to check it. Nobody finds these in the code.
4. **Let reviews fill the gaps.** When a person has to supply context the AI review lacked, it goes into the map, and the gap is logged there. Decisions made in a change become an ADR at QED. The [kit change](workings/HUB-512-kit-keepalive.md) shows both.
5. **Spread reviews on purpose.** High-grade reviews go to the backup owner, with the owner available for questions. Agents explain their approach to anyone working in a component they don't own. The team tracks how many people changed or reviewed each core component in the last 90 days, and wants at least two.

## Where knowledge lives

Records live next to what they describe; `hub-docs` holds what spans repositories and the index to the rest ([where records live](../../theory/proof/04-working.md#where-records-live)).

| Where | What |
|---|---|
| Each repository | `docs/changes/` (its Workings), `docs/adr/` (decisions about that component only), `docs/working-theory/theory-settings.md` (a synced copy of the central settings), `AGENTS.md` linking the central repository and the contract |
| `kit-contract` | `CONTRACT.md` and the conformance suite |
| `hub-docs` | [Contributor guide](project.md), [component map](component-map.md), cross-component ADRs, explorations, [settings](theory-settings.md), decisions and baselines |

Use the component map to find the relevant repository, then follow its change records or linked PRs to the Working. For cross-repository changes, choose one home and link it from each affected PR. [Kit change](workings/HUB-512-kit-keepalive.md)

The settings are decided once, in `hub-docs`, but a skill or CI agent in a connector repository usually has only that checkout. So each repository carries a copy whose `Source:` line names the central version. When the central file changes, a workflow in `hub-docs` opens a PR in each repository. The PR shows the difference, and the repository's component owner reviews it like agent configuration, never through an unattended merge. A copy can add rows for its own component, such as protected paths, or tighten a central value. Relaxing one needs a change to the central file.

## Roles and testing

The [backup owners](theory-settings.md#roles) help spread knowledge through reviews. Priya and Yusuf maintain the [test suites and execution permissions](theory-settings.md#testing). AI can triage CI results. The team plans to try scripted checks with test identities in an isolated namespace before considering [shared environments](../../theory/proof/08-ai-test-runs.md#shared-environments-t3).

## Measures

The [starter dashboard](../../theory/proof/06-measuring.md#a-starter-dashboard), plus three numbers for this project:

- **People per core component:** who changed or reviewed it in the last 90 days, at least two.
- **Kit parity lag:** days between the first and the last kit shipping the same contract change.
- **Automated changes that dropped out,** by reason. Separate eligibility problems from missing checks and unstable runs.

## First steps

1. **Take a baseline** from the last weeks of PRs (`/theory:analyze baseline`), so later changes can be compared.
2. **Seed the component map** in the week of 9 November, once Security had cleared code, tickets and CI results for the team's AI tools (6 November). Include assumptions and what others operate.
3. **Write the kit contract page** and start the conformance suite from the TypeScript kit's tests.
4. **Set profiles and grades** (13 November): the grade in the PR template, backup owners in `CODEOWNERS`.
5. **Turn on `auto:ai-review` (13 November), then `auto:rebuild` and `auto:conn-deps` (20 November),** and review them after four weeks.

**Left out for now:** test levels T2 and T3, agents building from tickets, and measuring from tool data instead of sampling.
