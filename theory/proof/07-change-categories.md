[← Proof](README.md)

# Change categories: when the change isn't a new feature

The [flow](01-flow.md) describes the common case: a new feature or planned change. Many changes start differently: a scanner reports a vulnerable base image, a bot proposes a dependency update, production breaks, or the business needs something faster than usual. The [five questions](README.md#five-questions) stay the same. What differs is where the intent comes from, what can be automated, and what can be shortened now and completed afterwards.

## How categories work

- **A category shapes the flow; the [profile](05-profiles.md) sets its rigor.** A rebuild in a formal-profile system is still a rebuild, with the approval and retention rules of the profile the team adopted.
- **Use categories as a reference.** Look up the risks the change actually presents. Name a category only where it selects a policy, automation or reporting rule. Reassess as scope changes. A label cannot override the actual effects.
- **The reach floor holds.** Review evidence must cover the change's reach ([context levels](02-context-window.md#context-levels)).
- **Some rules are never skipped,** in any category or expedited path: those marked in [where enforcement lives](README.md#where-enforcement-lives).
- **Automation** needs a [decided definition](05-profiles.md#automating-steps). A merge rule never authorizes production. Apply [release policy](05-profiles.md#production-authorization) separately.

## Overview

| Category | Intent comes from | Typical shape |
|---|---|---|
| [1. Feature or planned change](#1-feature-or-planned-change) | Request, exploration | The [flow](01-flow.md) |
| [2a. Rebuild](#2a-rebuild) | Scanner, schedule | Can be automated up to production approval under an accepted rebuild class |
| [2b. Dependency update](#2b-dependency-update) | Update bot, scanner | Automated for covered, low-reach updates; a normal change otherwise |
| [2c. Vulnerability fix](#2c-vulnerability-fix) | Advisory, pentest, report | Prioritized by severity, confidential until released |
| [2d. Codebase sweep](#2d-codebase-sweep) | Schedule, new rule or advisory | Current checks re-run over merged code; each finding opened as its own change |
| [3. Production defect](#3-production-defect) | Bug report, monitoring | Reproduce first, then fix the cause |
| [4. Urgent fix](#4-urgent-fix) | Incident | Mitigate first, then a shortened fix path, completed afterwards |
| [5. Urgent requirement](#5-urgent-requirement) | Business owner | Less waiting, not less checking |
| [6. Configuration and infrastructure](#6-configuration-and-infrastructure) | Any of the above | Often no code, but high reach |
| [7. Behavior-preserving change at scale](#7-behavior-preserving-change-at-scale) | Refactoring, migration | "Nothing changes" as the test intent, in reviewable batches |
| [8. Data and schema migration](#8-data-and-schema-migration) | A change to stored data | Expand, then contract; an explicit decision where it can't be undone |
| [9. Changes to the AI setup](#9-changes-to-the-ai-setup) | New model, tooling update, instruction change | A toolchain change, checked against known results |

## 1. Feature or planned change

The default, described in the [flow](01-flow.md). Where intent is still open, [explore](../sketch/README.md) first.

## 2a. Rebuild

A new build of an image or artifact with updated base layers or OS packages. Neither the team's own code nor its declared dependency versions change.

- **Compare inputs and outputs.** Under an accepted rebuild [class](05-profiles.md#example-classes), the pipeline compares the source revision and build instructions, base-image digests, and package inventories, and checks the differences against the approved scope. It scans the artifact and runs its required suites, including smoke tests.
- **Automatic acceptance** of a rebuild, even if no source merge occurs, must satisfy the [class conditions](05-profiles.md#merging-without-a-person). Escalate unexpected differences, missing evidence or remaining scanner findings. A new digest requires [release coverage](05-profiles.md#production-authorization).
- **The record is generated:** trigger (advisory IDs or schedule), policy and grade, input and artifact comparisons, suite results, scanner findings. With unchanged source and build instructions, the comparison is the scope check and review evidence.
- Where the policy doesn't cover the rebuild or the profile requires individual review, a person reviews it.

## 2b. Dependency update

**Patch and minor updates within policy, with low reach and tests that exercise the code using the dependency:**

- An update bot opens the change. The AI summarizes the changelog and release notes, and flags behavior changes, deprecations, new transitive dependencies, and install scripts.
- It may merge automatically once it meets the [class policy](05-profiles.md#merging-without-a-person), including a passing review of the dependency diff and impact, tests of the affected use, and the supply-chain checks below.
- **Check compatibility.** Before automating an update, test how the project uses the dependency, including for patch and minor releases.

**Supply-chain safeguards:**

- **Cooldown.** Take new releases only after a minimum age of a few days, so a compromised release is likely to be caught and pulled first. A security release may skip the cooldown; a person then approves the merge, unless a [security update class](05-profiles.md#example-classes) with a deliberately shortened cooldown covers it.
- **Changelogs and packages are untrusted input.** Release notes can carry injected instructions, and a package can carry malicious install scripts. Check provenance or signatures where the ecosystem supports it.

**Major or breaking updates, or dependencies the tests don't exercise,** become a normal change with a test intent. The AI can do much of the migration; the review loop checks it like any other change.

## 2c. Vulnerability fix

A vulnerability that needs changes to the team's own code, or a dependency update that does.

- **Severity and exploitability set the priority.** An actively exploited vulnerability follows the [urgent fix](#4-urgent-fix) path.
- **Dependency-only fixes can be automated; code fixes aren't, by default.** A vulnerability closed by a dependency update alone is a [dependency update](#2b-dependency-update), and can follow a security update class where the project has one. A fix in the team's own code is reviewed by a person: it touches security-relevant code, and an AI can make a finding disappear without closing it.
- **Confidential until released.** Access to the record, branch, and test traces is restricted until the fix is deployed. AI tools are used only under terms acceptable for confidential information.
- **A test proves the vulnerability is closed,** without exposing a working exploit before release.
- **Look for the same pattern elsewhere.** Have the AI search the codebase and related components. Each further occurrence is in scope or becomes its own change.

## 2d. Codebase sweep

A merge-time check judges a change against that day's rules. A rule added later, a vulnerability published later, or slow drift in duplication and complexity reaches code that no new change touches.

- **Re-run the current checks over merged code:** static analysis, security and secret scans, convention checks. On a schedule, and whenever a check, rule, or advisory changes.
- **A sweep opens changes; it doesn't fix in place.** A vulnerability becomes a [vulnerability fix](#2c-vulnerability-fix); the same mechanical fix in many places becomes a [change at scale](#7-behavior-preserving-change-at-scale); anything else a normal change.
- **Sort before opening.** A new rule can flag hundreds of places. Group by pattern and component, start with the most severe, and pace the rest to review capacity. A finding the team keeps is recorded with an owner and reason, so the next sweep doesn't reopen it.
- **A new merge-time rule starts with a sweep,** so old violations are fixed or recorded instead of blocking unrelated changes.

## 3. Production defect

- **Reproduce first.** A failing test or scripted check that shows the defect is the test intent. Once the fix passes it, it keeps the defect from returning.
- **Cause, not symptom.** The review asks whether the fix addresses the root cause; an AI can make a symptom disappear convincingly.
- **Use the history.** Look up recent Workings in the affected area. If the defect traces to a change, link it; that feeds the [measures](06-measuring.md).

## 4. Urgent fix

An incident with ongoing user or business impact.

**Mitigate before fixing.** Roll back, switch a flag off, change configuration, or scale, choosing the least risky option. The way out recorded at the original change's [acceptance](01-flow.md#qed) is usually fastest. Rollback has limits: data migrations and messages already sent may not be reversible.

**AI during the incident** gets read-only access to cleared diagnostics and proposes hypotheses and mitigations with evidence. People act on production. Use the recovery plan when the incident policy or release approval covers the operator, action and target. Otherwise obtain authorization from the incident lead or release owner and record it in the incident. Send only the diagnostic material needed to [tools cleared for it](#data-sent-to-ai-tools).

**The shortened fix path,** where a code or configuration fix is still needed right away:

- focused review of the fix and the actual scope. Use AI only when appropriate and cleared. If required but unavailable, keep the check pending unless validly deferred.
- a second person looks at the change, even briefly, such as the on-call peer. With the [solo setting](05-profiles.md#when-one-person-does-everything), the owner takes a deliberate second look;
- the reproduction test and a regression check of the critical path;
- a minimal record: incident link, reason, scope check, what ran;
- acceptance of this version by the decision owner, or by the on-call authority the project names for incidents. Evidence still covers the reach; only its depth is deferred.
- production deployment with explicit approval.

**Completed afterwards, by a set deadline:** review at the profile's level, the complete record, the reproduction test made permanent, and a post-incident review whose lessons feed back into instructions, tests, and checks ([QED](01-flow.md#qed)).

## 5. Urgent requirement

A business need for faster delivery, such as a contractual date, a regulatory deadline, or a market opportunity. Unlike an urgent fix, nothing is broken.

- **Cut the waiting, not the checking.** Prioritize the change in review queues, run review and testing in parallel, schedule reviewers in advance.
- **Cut scope before rigor.** Deliver the essential part first and defer the rest as follow-ups.
- **A disabled flag can buy time.** Deploy behind it, and at deployment approval record who may be exposed at activation, which checks must pass first, and any release date. Keep it off until the [activation conditions](#6-configuration-and-infrastructure) are met.
- **Reduced checks only by explicit decision.** Where the expedited path permits a deferral, the decision owner authorizes it and accepts the extra risk. Often that is the business owner who wants the speed. The record names what was shortened and by when it is completed.

## 6. Configuration and infrastructure

GitOps changes, infrastructure code, environment settings, feature flags.

- **Often no code, but high reach.** Configuration wires components together, so the Context Window starts at the solution level ([context levels](02-context-window.md#context-levels)).
- **Use the tool's preview as evidence.** A plan or dry-run output shows what will actually change; compare it with the Scope.
- **Rollout and back-out are always part of acceptance,** staged where possible.
- **Activate a flag only within its approved rollout.** Once the required checks pass and audience and timing match the approval, the release owner enables the flag, records it, and observes the effect. A wider audience, such as customers after a staff-only rollout, needs fresh release authorization, and a fresh decision by the decision owner if the risk changes. A missing activation check holds the rollout unless an authorized expedited path permits deferring it.

## 7. Behavior-preserving change at scale

For refactorings, framework migrations, API replacements and mass renames, size each batch so someone can verify that behavior stays the same.

- **The test intent is "nothing changes".** Existing tests must pass. Any test edit beyond mechanical adjustment is a review item, as with any [test repair](03-testing.md#guiding-rules).
- **Batches sized for review,** with generation paced to review capacity.
- **Owners of affected components are told** before their code changes.
- **[decide per project]** Whether later batches get lighter review once earlier batches with the same pattern passed without findings.

## 8. Data and schema migration

Schema changes, data backfills, format conversions. This is where "acceptance includes the way out" most often has no easy answer.

- **Expand, then contract.** Add the new structure while the old one keeps working. Keep both versions' reads and writes compatible during rollout and while code rollback is promised, for example through a compatibility layer or synchronized writes. Test mixed versions and rollback after new writes. If the old version can no longer read current data, name that boundary and use the explicit recovery plan. Remove the old structure in a later change.
- **Test against realistic data:** synthetic or masked, with production-like volume and edge cases. Measure how long the migration takes and what it locks.
- **Irreversible steps are an explicit decision.** Where a step can't be undone, such as dropping a column or converting data in place, acceptance says so, names who accepted it, and states the recovery path and its cost.
- **Data fixes in production,** such as correcting individual records, follow the same rules: a scripted, reviewed change, never an ad-hoc edit by an agent.

## 9. Changes to the AI setup

The models, agent tooling, instructions, and settings the flow relies on are part of the toolchain. Changing them changes results without any code changing.

- **Model changes.** Before switching, rerun the **reference set**, a fixed set of test and review cases with known outcomes, including the examples from the [decision to replace a manual check](08-ai-test-runs.md#before-replacing-a-manual-check). Compare verdicts with the expected outcomes so the [test function](README.md#roles) sees which failures the new model misses.
- **Agent tooling is a dependency.** Third-party MCP servers, skills, plugins, and extensions follow the [dependency update](#2b-dependency-update) rules: pinned versions, a cooldown, provenance checks. Unlike a library they act with the agent's permissions, so an update is reviewed as agent configuration, never merged automatically.
- **Settings that decide how changes are judged count too:** which model reviews, whether an AI approval counts toward required approvals, auto-merge rules, agent identities and permissions, protected paths. Changing one is reviewed like agent configuration, and its effect is checked in the [measures](06-measuring.md). Enabling merges without a person is the [policy decision](05-profiles.md#merging-without-a-person).
- **Instructions and prompts are reviewed as code,** like any agent configuration ([review criteria](01-flow.md#review-loop)). After a change, check the measures that depend on it, such as review findings that mattered.
- **Instructions are pruned, not only extended.** Lessons fed back at [QED](01-flow.md#qed) make instruction files grow, and memory files agents write for themselves grow faster. Stale and contradictory rules change what agents believe they may do, and a pile of defensive rules can leave them no permitted work. On a set schedule, and whenever agents stall or ask back on work plainly in scope, a person removes superseded and conflicting rules, merges duplicates, and drops rules whose reason nobody can name. A pruning is reviewed like any instruction change.

## Data sent to AI tools

Which code and data may reach which AI tools is decided per environment and category. Defaults that hold everywhere:

- **A request covers the repository it concerns.** Someone who may work on a repository and asks an approved agent to change it clears its code and history for that agent, unless a rule says otherwise. Asking again for every fix protects nothing and trains people to click yes. Other repositories, remote logs and other tools need their own decision.
- **Only data cleared for a tool reaches it.** Confidential code, personal data, and security findings each have their own rules; vulnerability fixes and incidents need the strictest.
- **As little as the question needs.** Give agents filtered or masked excerpts, not whole log streams or databases.
- **Stored traces inherit the data's rules.** A [full trace](08-ai-test-runs.md#full-trace-for-every-run) or incident transcript holds whatever the agent saw, so it is stored and deleted under that data's rules.

## Expedited paths

Categories 4 and 5 shorten the flow. To keep them from becoming the normal route:

- **A named person invokes them:** the on-call engineer or incident lead for urgent fixes, the business owner for urgent requirements. Who exactly is **[decide per project]**.
- **Each deferral is authorized separately.** Invoking the path defers nothing by itself. The person accepting this version under the expedited path, the decision owner or the named on-call authority, authorizes each deferred check and accepts the remaining risk. A check owned by security, compliance or another function also needs its owner's agreement.
- **The record names each deferred check,** who authorized it, the remaining risk, who completes it, and the deadline. The never-skipped rules and any mandatory approval due at this stage still apply.
- **Watch the share of expedited changes.** If "urgent" becomes the norm, the regular flow is too slow or the path is misused ([measuring](06-measuring.md)).
