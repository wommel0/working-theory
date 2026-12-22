<!-- theory-settings: v1 -->
# Working Theory settings: Shipping hub

<!-- Example: the settings file of the shipping hub example (see README.md). Fictional people and dates; illustrative tooling. -->

The change skill and its steps (`proof-*` and `sketch-*`) read this file, and so do `theory-assist`, `theory-init` and `theory-resume` when it exists. It is agent configuration: change it by PR and review it like code.

Source: this is the central file in `hub-docs`. Each repository whose skills run carries a synced copy in `docs/working-theory/theory-settings.md` ([README › Where knowledge lives](README.md#where-knowledge-lives)).

The values come from the adaptation analysis (`decisions.md`). Use these labels for decisions and permissions.
- **decided:** who decided, and when;
- **proposed:** from the analysis, not yet decided;
- **default:** Proof's default, still to confirm;
- **concept floor:** a rule Proof never relaxes, in any profile or category.

For permissions, only a matching **decided** row can widen access. This includes data clearance, test autonomy levels, and access to another tool or environment. A row marked proposed doesn't widen anything: keep the last decided value, or the restrictive default. With no clearance for a source and receiving tool, ask for a clearance decision or a cleared summary before retrieving or sending the material. Test execution and direct repairs require a decided level for that suite or environment. Triage and proposals on cleared results (T0, T1) follow the default unless a decided row restricts them. For other missing settings, use the skill's default and say so.

Deciders: the security officer for data and confidential work; component owners for profiles and protected paths; Priya for the map, ADRs and testing; Omar for AI review and kit compatibility; the product owner for Sketch roles and urgent requirements; otherwise Lena, the service owner, who decides team-wide settings with the team. Pending proposals live in `decisions.md` and are listed under their section, outside the active values.

Installed templates: all `proof-*` and `sketch-*` templates · template version 0.1.0 · 2026-12-14

## Shared expectations

### Organization requirements

| Source and owner | When it applies | Required outcome or evidence |
|---|---|---|
| Company AI agreement, Security | Before an AI tool reads or receives project material | Use only the approved tools and data categories in [Data sent to AI tools](#data-sent-to-ai-tools). |

### Team implementation and conventions

| Requirement or convention | Local check or shared location | Owner or reader | Status |
|---|---|---|---|
| AI agreement | Incident tooling supplies masked excerpts. Keep raw connector payloads out of model context. | Security | decided (security officer, 2026-11-06) |
| Handover convention | Link every affected PR to the shared record in the first affected repository. | Component owners and anyone resuming work | decided (Lena, 2026-11-13) |

### Individual choices

Apply the user's current preferences for planning, explanation, challenge and feedback within those limits. A request for this task can override a personal default. Never derive authority from a preference or save a person's choices in shared files. Without a stated preference, give the smallest useful answer and offer more help only where it matters.

For example, someone new to a kit can ask for a worked example. Its maintainer might start with a failing contract test. Both link the applicable compatibility results in the same place.

### Reviewing shared practices

At the monthly retrospective, ask which step could disappear or shrink. Keep a trial only if safeguards hold and effort falls across author, reviewer and successor.

## Data sent to AI tools

An empty value means not cleared: the skills ask for a decision or a cleared excerpt. This applies as soon as the file exists, including to the standalone skills.

| Material | Cleared for | Status |
|---|---|---|
| This repository's code and history | the team's coding agent and reviewer models under the company AI agreement, including subagents and fresh sessions | decided (security officer, 2026-11-06) |
| Related repositories (settings › Context Window) | the same | decided (security officer, 2026-11-06) |
| Ticket and requirement text | the same | decided (security officer, 2026-11-06) |
| CI results and logs | the same | decided (security officer, 2026-11-06) |
| Production logs, incident data, personal data | masked excerpts only, through the incident tooling; never raw call payloads from connectors, which carry customer data | decided (security officer, 2026-11-06) |
| Confidential work (vulnerabilities, incidents) | the security team's approved tool only | decided (security officer, 2026-11-06) |

## Profile

| Area (path or component) | Profile | Status |
|---|---|---|
| `auth`, `router`, `registry` | rigorous; always-read areas under AI review | decided (Lena and Omar, 2026-11-13) |
| `rabbitmq`, `hub-deploy` | rigorous | decided (Priya, 2026-11-13) |
| `kit-ts`, `kit-python`, `kit-java`, `kit-contract` | rigorous; solution-level context for every change | decided (Omar and Tom, 2026-11-13) |
| `conn-*` connectors | napkin; the grade rises for write actions and personal data | decided (Lena, 2026-11-13) |

## Roles

| Concept role | Here | Status |
|---|---|---|
| Developer | the person making the change | default |
| Decision owner (acceptance) | Connectors: the developer. Core, infrastructure, kits: the component owner, or the backup owner when the owner made the change (`CODEOWNERS`, component map) | decided (Lena, 2026-11-13) |
| Release owner (deployment, stop and recovery) | Weekly connector batch: Lena, backup Omar; neither approves a batch with their own change or a step they own. Core, infrastructure and new connectors: a person independent of the author and of any automation owner involved. | decided (Lena, 2026-11-13) |
| Human reviewer | another team member; for grade high, preferably the component's backup owner | decided (Lena, 2026-11-13) |
| Test function | Priya; backup Yusuf | decided (Lena, 2026-11-13) |
| Approver / auditor | not required | decided (Lena, 2026-11-13) |
| Automation owner and fallback owner | per automated step, under Automated steps | default |
| Idea owner (Sketch) | the product owner for connectors users ask for; otherwise the developer | decided (product owner, 2026-11-13) |
| Exploration decision owner | the developer, for explorations they run alone | default |
| Exploration decision owner, with customers or larger investments | the product owner | decided (product owner, 2026-11-13) |
| May hand over an exploration to Proof | the exploration's decision owner | default |

## The Working

| Setting | Value | Status |
|---|---|---|
| Format | `markdown` | decided (Lena, 2026-11-13) |
| Location | `docs/changes/<ticket>-<slug>.md` in the repository of the change; without a ticket, such as a bot update, `<repository>-<PR>-<slug>.md`; for a change across repositories, in the first affected one, linked from every PR | decided (Lena, 2026-11-13) |
| Depth | Five sections. Link checks directly on low-risk changes. Add required reviews and rollout detail for wider reach. | decided (Lena, 2026-11-13) |
| Ticket key pattern | `HUB-[0-9]+` | decided (Lena, 2026-11-13) |
| OpenSpec | not used | decided (Lena, 2026-11-13) |
| Sketchbooks | `hub-docs/explorations/<YYYY-MM>-<slug>.md` | decided (Lena, 2026-11-13) |

## Building

| Setting | Value | Status |
|---|---|---|
| AI asks back | before changing anything outside the agreed scope; in core and kits also before changing a public interface or message format | decided (Lena, 2026-11-13) |
| Plan stored in the record | decisions only | default |
| Split threshold | about 400 changed lines outside generated code, or more than one core component in one change | proposed |
| Improvement rounds | at the developer's choice after a working iteration; proposals stay within the agreed scope | default |
| Fix attempts per cause | Interactive suggestion of three. Unattended steps require an enforced cap and fallback. | default |
| Protected paths | the default list, plus `kit-contract/**`, the conformance suite, and `hub-deploy/**` | decided (Omar and Priya, 2026-11-13) |
| Protected settings | the code host's branch rules and rulesets, required reviews and checks, auto-merge, whether AI approvals count, agent identities and permissions | default |
| Agent changes to protected paths and settings | Only on a specific authorized request with independent owner review. Never to bypass checks. | concept floor |

## Context Window

| Setting | Value | Status |
|---|---|---|
| Level available today | 2: the map and the related repositories below, in developer sessions and CI. `dev` only through a person. | decided (Priya, 2026-11-13) |
| Architecture map | `hub-docs/architecture/component-map.md`, linked from every repository's `AGENTS.md` | decided (Priya, 2026-11-13) |
| Related repositories | `auth`, `router`, `registry`, the three kits, `kit-contract`, `hub-deploy`, `hub-docs`; connectors by name in the map | decided (Priya, 2026-11-13) |
| Deployment and configuration | `hub-deploy`: Flux, Kustomize overlays per environment | decided (Priya, 2026-11-13) |
| API specs and contracts | `kit-contract/CONTRACT.md` (draft reviewed in HUB-512). Record the kit protocol version in the map. See `registry/schema/` for configuration. | proposed |
| Recent Workings | at the Working location, found by path or component | default |
| Running environment for reviews | none | default |

Pending proposal (`decisions.md`), not in effect: read-only access to `dev` for review agents.

## AI review

| Setting | Value | Status |
|---|---|---|
| Reviewer | Select for the assigned question and available context. | default |
| How the reviewer runs | CI and developer sessions use only tools cleared for the material. Security routes confidential work to its approved tool in a restricted workspace. Unclear clearance leaves review pending. | decided (Omar, with the security officer, 2026-11-13) |
| Rounds | one, another after material fixes; for core and kits, a reviewer from another model family when a contract question stays open | decided (Omar, 2026-11-13) |
| Additional review criteria | Kits: the same behavior in all three, or the plan says why not; contract changes match `CONTRACT.md` and the conformance suite | decided (Omar, 2026-11-13) |
| Areas a human always reads | token handling in `auth`; authorization and routing in `router`; tenant isolation; secrets; anything that changes internet exposure; write actions in connectors | decided (Lena, 2026-11-13) |
| Confidential findings | the security team's tracker; readable records name only that one is open and its owner | decided (security officer, 2026-11-06) |

## Testing

| Setting | Value | Status |
|---|---|---|
| Test timing | alongside the code | default |
| Suites and where they run | unit tests per repository (CI); conformance suite for each kit (CI, required); version-skew suite for kit and core changes (CI, against the images deployed in `dev`); hub smoke test in `dev` (client → router → auth → connector, over RabbitMQ) after each deployment and on each candidate of an unattended merge class before it merges | decided (Priya, 2026-11-13) |
| Supported versions for version-skew tests | the current and the previous minor of each kit | decided (Omar, 2026-11-13) |
| Test plan reviewed by | Where a plan is needed, the people relying on it and any mandated reviewer | default |
| Re-runs of failed jobs | at most one per job, only when it stopped before any test ran or failed on something the change doesn't touch; proposed unless a decided level includes triggering runs | default |
| Base comparison for pre-existing failures | look up the same check by the candidate's actual base SHA and confirm comparable inputs and environment | decided (Priya, 2026-11-13) |
| Traces of AI-executed tests stored at | `hub-docs` restricted storage, 90 days | proposed |

| Environment or suite | Test autonomy level | Status |
|---|---|---|
| All environments | T0: AI plans and writes tests; people or CI run them | default |
| CI results | T1: AI triages results and proposes updates; nothing applied without review | decided (Priya, 2026-11-13) |
| Shared `dev` | T1 until the shared-environment rules are in place | decided (Priya, 2026-11-13) |

Pending proposal (`decisions.md`), not in effect: T2 in the planned `test-isolated` namespace, for scripted checks by an AI agent acting as a hub client, with test identities and stubbed company systems.

## Human review and acceptance

| Setting | Value | Status |
|---|---|---|
| Human review | by grade. High: a person other than the author, preferably the backup owner, code read in always-read areas. Medium: through the Working, investigate the consequential claims directly. Low: on request. | decided (Lena, 2026-11-13) |
| Review conclusion | what changes, within scope, main remaining risk, decision | default |
| Production approval | A second person approves the version before production. Link an existing approval that covers the release. | decided (Lena, 2026-11-13) |
| Rollout and back-out | stated for every change with runtime reach; core and infrastructure roll out staged, one router replica or one tenant first | concept floor; staging decided (Lena, 2026-11-13) |
| Risk grades | high, medium, low, from the actual differences; criteria below | decided (Lena, 2026-11-13) |
| Classes that may merge without human review | `auto:rebuild` and `auto:conn-deps`, under Automated steps | decided (Lena, 2026-11-20) |
| AI approval counting toward required approvals; automatic merge on an AI approval | off for every class. The protected merge job verifies the class's required results. A passing AI review is required for connector dependency updates. | concept floor; off for every class decided (Lena, 2026-11-13) |

### Risk grades

| Grade | Changes |
|---|---|
| High | runtime behavior or configuration of core or infrastructure; the contract (kit public API or wire behavior, registry schema, RabbitMQ queues and exchanges); an always-read area; a new connector, or an action that writes or reaches personal data; missing evidence |
| Medium | kit internals without a contract change; new read-only actions or data sources in a connector; shared CI templates |
| Low | documentation without runtime effects, connector changes within existing actions and permissions with bounded effects, or an artifact-only rebuild whose input changes and evidence show equivalently bounded effects. Grade the actual differences before checking automation eligibility. |

### Production policy

A person independent of the author approves the candidate and environment. For a bot-built release, that person is also independent of the automation owner. Connectors go out in a weekly batch approval, security updates individually the same day. A new connector goes out with its registration, approved one by one like core and infrastructure, which roll out staged. No alternative release approver is decided.

## Automated steps

All active steps use the following common limits. CI stops on the first failure or incomplete verdict, with no autonomous repair or retry. It labels the change `<name>:dropped` and assigns the fallback owner. Only decided policies can run. Both unattended merge classes require a low grade from the actual differences, no protected or always-read change, tests that exercise the affected behavior and none weakened, all applicable checks passing on the candidate and a back-out without coordination. The independent production approval remains separate.

**Enforcing unattended merges.** The protected `unattended-merge` job is the only holder of the unattended merge app credential. The rebuild pipeline and Renovate open and update candidate PRs. Renovate automerge and GitHub auto-merge are off for these PRs. Delivery branch rules restrict who can update the branch and require current-base checks. The merge app uses the PR merge endpoint under those rules without bypass authority. A person uses the usual approval path for a PR handed back by automation. [GitHub merge API](https://docs.github.com/en/rest/pulls/pulls#merge-a-pull-request)

For each candidate the job runs after the class's required jobs, including when one is skipped. It checks the approved class, actual grade, and explicit successful execution of each required check from the protected workflow on the candidate head, current base, and tested image digest where relevant. It requires the cleared reviewer's explicit `pass` for classes that need it. If all criteria hold, it submits the merge with the verified head SHA. A changed head or base requires a new evaluation. The gate sends incomplete or failing candidates to the fallback owner. If the gate itself never reports, the automation owner hands the unmerged candidate back. [GitHub skipped checks](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks)

### auto:ai-review

| Field | Value |
|---|---|
| Covered action | AI review in CI |
| Authority, scope, exclusions, environment | CI comments only on PRs cleared for the reviewer. Exclude confidential and unclassified work. Never approve or merge. |
| Trigger and category | On each revision, the protected workflow checks the repository's access classification and clearance for the tool before granting it access to PR text, files, logs or metadata. |
| Built or run by (identity, permissions) | CI job `ai-review` reads only cleared inputs needed for the review, including relevant parts of the map and related repositories. It writes one PR comment. |
| Criteria and evidence | Posts a review round with a context statement. The protected job also emits the verdict and candidate identity for `unattended-merge`. A PR comment alone cannot satisfy the check. |
| Required checks and reviewers | none |
| Enforced retry limit and fallback trigger | No retry. The author refers missing or disputed clearance to Security. Confidential reviews stay in the restricted workspace. Record only the permitted status and owner outside it. A skipped job cannot satisfy an unattended merge check. |
| Implemented by (setting, branch rule, or workflow) | workflow `.github/workflows/ai-review.yml` (protected path) |
| Deployment | none |
| Owner | Omar |
| Fallback owner | the PR's author |
| Review date · sampling rate | 2027-03-01 · findings that mattered, from the review logs, monthly |
| Status | decided (Lena, 2026-11-13) |

### auto:rebuild

| Field | Value |
|---|---|
| Covered action | merge without a person; deploy to `dev` |
| Authority, scope, exclusions, environment | merges rebuild PRs it opened and deploys them to `dev`; production stays with the release approval |
| Trigger and category | base-image advisory or weekly schedule; rebuild (2a) |
| Built or run by (identity, permissions) | the CI pipeline writes its rebuild branch. The protected merge job holds the merge app credential. |
| Criteria and evidence | the common conditions above and in `05-profiles.md` › Merging without a person, plus: unchanged source and build instructions; input and package differences within the base-image policy; image scan without a new finding |
| Required checks and reviewers | unit tests, image scan, hub smoke test with the candidate image deployed to `dev` before merge |
| Enforced retry limit and fallback trigger | the common limits above: no retry; the first failure or incomplete verdict labels the change `<name>:dropped` and assigns the fallback owner |
| Implemented by (setting, branch rule, or workflow) | `unattended-merge` checks rebuild evidence for this class and merges the verified candidate. |
| Deployment | `dev` automatically. Production: Connectors in the weekly batch approval; core and infrastructure one by one, staged. |
| Owner | Priya |
| Fallback owner | the component owner in `CODEOWNERS` |
| Review date · sampling rate | 2027-03-01 · two merged rebuilds a week, read by the owner |
| Status | decided (Lena, 2026-11-20) |

### auto:conn-deps

| Field | Value |
|---|---|
| Covered action | merge without a person; deploy to `dev` |
| Authority, scope, exclusions, environment | merges dependency updates in `conn-*` repositories and deploys them to `dev`; a kit minor release only after the canary week; production stays with the release approval |
| Trigger and category | Renovate, in `conn-*` repositories only; dependency update (2b) |
| Built or run by (identity, permissions) | Renovate opens and updates PRs. The protected merge job holds the merge app credential. |
| Criteria and evidence | the common conditions above and in `05-profiles.md` › Merging without a person, plus: patch or minor; tests exercise the connector's use of the dependency; 7-day cooldown; provenance checked where the ecosystem supports it; no new install scripts; the AI changelog summary flags no behavior change; a kit minor release only after two canary connectors ran it a week in production |
| Required checks and reviewers | unit tests; hub smoke test with the candidate image deployed to `dev` before merge; `auto:ai-review` with a passing verdict covering the change’s reach |
| Enforced retry limit and fallback trigger | the common limits above: no retry; the first failure or incomplete verdict labels the change `<name>:dropped` and assigns the fallback owner |
| Implemented by (setting, branch rule, or workflow) | Renovate `automerge: false`. `unattended-merge` checks dependency evidence for this class and merges the verified candidate. |
| Deployment | `dev` automatically; production in the weekly batch approval |
| Owner | Tom |
| Fallback owner | the connector's owner in `CODEOWNERS` |
| Review date · sampling rate | 2027-03-01 · one in ten merged updates read; incidents traced by label |
| Status | decided (Lena, 2026-11-20) |

### auto:conn-security

| Field | Value |
|---|---|
| Covered action | merge without a person; deploy to `dev` |
| Authority, scope, exclusions, environment | as `auto:conn-deps`, for updates that close a security advisory |
| Trigger and category | a security advisory, through Renovate, in `conn-*` repositories; dependency update (2b) |
| Built or run by (identity, permissions) | as `auto:conn-deps` |
| Criteria and evidence | the common conditions above and in `05-profiles.md` › Merging without a person, plus: as `auto:conn-deps`, with a 2-day cooldown; provenance required; the scanner confirms the advisory is closed |
| Required checks and reviewers | as `auto:conn-deps` |
| Enforced retry limit and fallback trigger | the common limits above: no retry; the first failure or incomplete verdict labels the change `<name>:dropped` and assigns the fallback owner |
| Implemented by (setting, branch rule, or workflow) | As for `auto:conn-deps`, with the `security` package rule. |
| Deployment | `dev` automatically; production approved individually, the same day |
| Owner | Tom |
| Fallback owner | the connector's owner in `CODEOWNERS` |
| Review date · sampling rate | 2027-03-01 · every merged update read in the first month |
| Status | proposed: after four clean weeks of `auto:conn-deps` |

## Document templates

| Setting | Value | Status |
|---|---|---|
| Document templates folder | `docs/working-theory/templates/` | default |
| PR/MR template | `.github/pull_request_template.md`, with fields for the grade and the automated step | decided (Lena, 2026-11-13) |
| ADRs | `hub-docs/adr/` | decided (Priya, 2026-11-13) |

## Lessons

| Setting | Value | Status |
|---|---|---|
| Agent instructions file | `AGENTS.md` in each repository, with a shared section that links the map and the contract | decided (Priya, 2026-11-13) |
| Lasting decisions go to | `hub-docs/adr/` and the map | decided (Priya, 2026-11-13) |

## Change categories and expedited paths

| Setting | Value | Status |
|---|---|---|
| Urgent fix invoked by | the on-call engineer | decided (Lena, 2026-11-13) |
| Urgent requirement invoked by | the product owner | decided (product owner, 2026-11-13) |
| Deferrals authorized by | the decision owner; a check owned by another function also needs that owner | default |
| Deadline for completing shortened work | five working days | decided (Lena, 2026-11-13) |
| Automated dependency and security updates | defined under Automated steps | default |
| Cooldown for new releases | seven days; two days for security updates once `auto:conn-security` is decided; until then a person approves security updates | decided (Lena, 2026-11-20) |

## Sketch

| Setting | Value | Status |
|---|---|---|
| Time box per round | one day | default |
| Customers who may see early prototypes, and under which agreements | none | default |
| Recordings of feedback sessions kept for | until the exploration closes | default |

Pending proposal (`decisions.md`), not in effect: internal pilot users of a new connector may see prototypes, under the internal pilot agreement.

## Measures

| Setting | Value | Status |
|---|---|---|
| Collected | the starter dashboard; people per core component (90 days); kit parity lag; automated changes that dropped out, by reason | decided (Lena, 2026-11-13) |
| Looked at by, how often | the whole team, in the monthly retrospective | decided (Lena, 2026-11-13) |
| AI involvement segments | agent / assisted / none / automation; from an "AI tools/models" line in the Working's header where recorded, else from metadata | default |
| Labels of automated steps | each step's name, under Automated steps | default |
