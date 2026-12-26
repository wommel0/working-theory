[← Proof](README.md)

# Adapting to the project: settings and profiles

How much rigor fits depends on:

- how critical the software is;
- which regulations apply;
- how experienced the team is with AI tools;
- the state of the codebase: a legacy codebase without tests needs more human attention than a clean, modular, well-tested one.

Profiles set rigor; [change categories](07-change-categories.md) set the shape of a change, such as a rebuild or an urgent fix. Choose each setting on its own. Whatever the choice, review evidence must cover the change's reach ([context levels](02-context-window.md#context-levels)).

## Settings

Start with the organization's requirements and the harm a change could cause. Use [shared conventions](../shared.md) for what others must find. Choose guidance separately. A developer can request coaching on a low-risk task or work independently on a high-risk one without changing the controls.

| Team decision | What changes it |
|---|---|
| Evidence and approval required | Reach, reversibility, exposure, obligations and missing context |
| Depth and retention of the Working | What a successor or reviewer needs and what must be retained |
| Which steps may run unattended | Enforceable limits, observability, fallback and evidence from past runs |
| Access and AI test permissions | Data and effects in the particular environment, even for prototypes |

## How finished it has to be

Between a throwaway sketch and a production release lies a product that is built properly but still early. Say which one applies, for the project or for an area.

- **Early.** Nobody outside the team relies on it yet. A change needs sound structure, tests for the rules that matter and a list of known limits. Polish, rare cases, compatibility with earlier versions and rollout plans can wait. The owner often judges by trying it.
- **Production.** People or data depend on it. Evidence covers the reach, including compatibility, rollout and recovery.

Early lowers the expected polish. It relaxes none of the [guarantees](README.md#where-enforcement-lives) that apply, such as data clearance, honest evidence and accountable acceptance. Moving an area to production is a change of its own, starting from the known limits.

## When one person does everything

With a single person on the project, nobody independent can review. Requiring it would block every change or invite a pretended review. Decide this once and record it in the project settings, with who decided and when. Without that record, the default of independent review applies.

With the solo setting, the owner's own review takes the place of every independent or second-person review in this guide, including protected configuration, urgent fixes and production approval.

- **The owner reads the actual change,** above all what an agent wrote, and accepts that version. [Explaining it back](01-flow.md#explain-it-back) helps here most, because nobody else will notice a gap. An agent can't give this approval or turn the setting on.
- **Records say "owner review",** never "independent review".
- **A fresh AI review is optional.** It can find mistakes but isn't a second person.
- **Other checks stay,** such as data clearance, secret detection, required tests and a way back. Production approval remains an explicit decision.
- **Outside obligations stay.** A regulation, customer or organization that demands independent approval still needs it.
- **It ends when a second person joins.** Then decide again who reviews what.

## Production authorization

**Default.** Require explicit approval of the candidate and environment by a person independent of the author. For a bot-built release the approver must be independent of the automation owner. Reuse an existing approval when it covers what ships. A batch can name several immutable artifacts.

**Alternative only by policy.** When binding obligations permit, the authorized policy owner may name a different human approver for a bounded class. Use the [same policy record](#automating-steps). Include eligibility, exclusions, evidence, environment, enforcement and expiry. Check it at release. A proposed rule, personal preference or automatic merge grants no authority. Missing, expired or out-of-scope alternatives restore the default. Hold the release if authority is unclear.

For a project with one person, use the [solo setting](#when-one-person-does-everything).

**During rollout.** When an artifact is rebuilt, pause the affected rollout. Identify versions already live, check compatibility while both versions run and verify the recovery path. The release owner resumes only once the new digest is covered. Unaffected stages retain approval only if their dependencies and assumptions still hold. Even without a merge, an authorized person can cover acceptance and release in one decision if eligible for both. See [QED](01-flow.md#qed).

## Risk per change

Each change can carry a grade. The team chooses its scale; the rules here only distinguish low from higher. Grades are optional for personally accepted changes. An unattended merge class needs an explicit low grade.

A provisional grade from the expected reach, at kickoff or [routing](#routing-before-an-agent-builds), sets the initial review depth within adopted controls. The evidence below sets the final grade, which can stay the same or rise but never fall; a rise deepens the review. No grade can relax an obligation.

- **Final grade by reach, from evidence:** the components the [scope check](01-flow.md#review-loop) finds in the source diff or rebuild inventory, who depends on them, whether the change can be backed out, the review verdicts, and whether it touches an area the team always reads, such as security boundaries, payments, or personal data. The builder's summary doesn't set the grade.
- **Missing evidence means the higher grade.** An open dependency check or a missing required result rules out the low grade.
- **An adopted profile sets a floor.** Example profiles carry no authority on their own. Where the adopted profile or a regulation requires independent human approval, the grade can increase the depth of review. It cannot remove the approval.

## Automating steps

What to automate is each project's decision, within its profile and the rules it works under; the guide doesn't prescribe it. A team may keep every step with people, or let bots and agents run some steps unattended, such as building a small change from a ticket, an AI review round in CI, a [test run](08-ai-test-runs.md#test-autonomy-levels), merging a class of changes, or deploying to development and QA. Where the profile or a regulation requires independent human approval, that approval stays with a person.

**Shared convention.** Give colleagues one place to find the policy for an automated step, unattended merge class or alternative release approver. This policy record can link existing policies and platform settings.

**Requirements.** The conditions below apply to the cases indicated. Merge and production require distinct authority even if one record describes both.

| What to establish | Where it matters |
|---|---|
| Name, authority, owner, scope, exclusions, environment, criteria, evidence and enforcement | All. Identify the mechanism or authorized manual check. |
| Trigger, identity, permissions, retry limit, stop control, fallback owner | Unattended steps. Limits must be enforced. On missing evidence, unexpected effects, failed criteria or exhausted retries, stop and hand back with Current state. |
| Required checks, reviewers, decision point and deployment boundary | Merge and deployment. Label each automated change with its policy and preserve results. |
| Permitted human approver and expiry | Alternatives to independent release approval. A policy never stands in for the actual release decision. |
| Review date, sampling and response to failure | All. The owner can suspend the policy. Point back to ordinary review or release approval. |

Changing the definition or its implementation is a [change to the AI setup](07-change-categories.md#9-changes-to-the-ai-setup) when it affects agent authority or enforcement.

### Merging without a person

The most consequential step to automate. Merging without a person accepting this particular version requires a low grade and a **policy accepted in advance**: a person still accepts the risk, once for a class of changes instead of for each change ([accountability](README.md#principles)). Author acceptance where allowed is still a personal decision, even without a separate peer review. The class definition is the policy for unattended merges. Each change's record names its class, its grade, and the evidence for both.

Use the [policy record](#automating-steps) above. Each class also meets the following conditions.

- **Check the effective merge rules together.** Can a change merge without a person accepting this version? If so, require an approved class before enabling that path. An AI approval may count toward a total while a separate gate still requires the owner's acceptance of this revision. Automatic merging after that decision remains individually accepted. An unattended path without an approved class is a gap.
- **Every class needs, before a change merges:**
    - a grade from a scope check of the source or artifact differences, with no protected path and no always-read area touched;
    - tests that exercise the affected behavior and, where the change edits tests, evidence they weren't weakened, such as a mutation score that held;
    - every required check passed on the revision or artifact being merged;
    - for unattended source and dependency merges specifically, at least one AI review and all required reviewers passing on context covering the reach. Unchanged-source artifact rebuilds with unchanged build instructions may use the approved input, package, scanner and test evidence instead.
    - a back-out that needs no coordination.
- **Check the policy against what happens.** Require individual acceptance or a valid pre-approved class at every merge or promotion that commits a change. Use a protected [test branch or environment](03-testing.md#when-tests-are-implemented-and-run) for pre-acceptance validation and audit the gate out of it. Sample unattended commitments and track post-release defects by class and grade using a comparable [observation window](06-measuring.md#a-small-set-of-measures). A class whose sampled defect rate rises goes back to human review until its criteria are fixed.

### Example classes

Starting points to adapt; a project picks its own, or none. Start with classes that already work this way, and widen only when the sampled results support it.

| Class | Trigger | Its own criteria, on top of the common ones |
|---|---|---|
| **Rebuild** ([2a](07-change-categories.md#2a-rebuild)) | Scanner, schedule | Unchanged source and build instructions; input and artifact differences within the approved scope; no remaining scanner finding |
| **Covered dependency update** ([2b](07-change-categories.md#2b-dependency-update)) | Update bot | Patch or minor within policy; cooldown passed; provenance checked; tests exercise the dependency's use; no new install scripts |
| **Security update of a dependency** ([2b](07-change-categories.md#2b-dependency-update)) | Advisory, update bot | As for a covered update, but with a cooldown the project shortens deliberately **[decide per project]**; the scanner confirms the advisory is closed. Without such a class, a person approves the merge. |
| **Mechanical fix** ([2d](07-change-categories.md#2d-codebase-sweep), [7](07-change-categories.md#7-behavior-preserving-change-at-scale)) | Sweep, formatter, lint autofix | Produced by a deterministic tool, not written by a model; test intent "nothing changes"; no test edits; batches small enough to sample |
| **Documentation only** | Agent or person | Touches documentation paths only; agent instructions and prompts excluded, since they are [AI setup](07-change-categories.md#9-changes-to-the-ai-setup) |

**Not a class by default:** a fix in the team's own code for a vulnerability ([2c](07-change-categories.md#2c-vulnerability-fix)). It touches security-relevant code, it is confidential until released, and an AI can make a finding disappear without closing it.

### Routing before an agent builds

If agents can pick up work independently, decide eligibility before building. Consider the component's criticality, expected reach, active incidents and areas the team always reviews. Send uncertain cases to a person. Determine merge eligibility from the actual diff. If the change exceeds the approved scope, hand it to the fallback owner.

## Example profiles (to adapt, not to adopt as-is)

These examples combine choices. No profile label alone grants permissions or waives required evidence.

| Profile | Example | Possible combination |
|---|---|---|
| Napkin | Internal copy edit | Short PR, diff inspection and targeted check. Author accepts where permitted. |
| Rigorous | API with separately deployed clients | Consumer checks, review by a colleague and staged rollout. Ask an AI reviewer to look for compatibility gaps if useful. |
| Formal | A regulated component | Requirements traceability, retained evidence, named independent approvals and inspection of designated code. |

A small project can need formal controls for one component. A short change can affect every client. Follow the actual reach.

## Decisions per project

Start with one change. Link existing answers and decide only what is needed now. When obligations or permissions are unclear, resolve them before the affected action. Use these prompts again when the scope grows.

| When relevant | Decide or locate |
|---|---|
| Shared work begins | Who owns the result and who can continue it? Where do intent, current state, dependencies and evidence live? Which data may reach which tools? |
| Others depend on a change | Which interfaces or areas require coordination, independent reading or a particular check? What triggers higher scrutiny? Who can resolve gaps? |
| Testing has side effects | Which environments and identities are permitted? Who owns the scripts, traces and permissions? |
| Automation is proposed | Who authorizes and enforces the definition, samples outcomes, stops it and takes over? What are the retry and resource limits? |
| Acceptance or release | Who accepts risk, who authorizes deployment and who can stop or recover it? Which exceptions are permitted, by whom and until when? |
| Practices are reviewed | What evidence would show that a step helps? Who consumes its output? What can be simplified? |

Keep local settings in the existing project configuration. A selected tool or regulated process may need more detail. Leave preferences such as learning style, feedback frequency and planning technique to the individual within those limits.
