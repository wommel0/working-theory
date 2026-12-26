# Proof: from request to accepted change

**Proof v0.2.0 · 26 Dec 2026**

Use Proof to take a request through verification and acceptance. If you are still deciding what to build, start with [Sketch](../sketch/README.md). The [shared principles](../shared.md) explain who decides what.

## Five questions

1. What should change?
2. Who or what depends on it?
3. How will someone know it worked?
4. Who accepts the result and its remaining risk?
5. **If the author became unavailable tomorrow, could someone else safely continue the work?**

The [Working](04-working.md#what-to-capture) records the answers: Intent covers the first and third, Scope the second, Decision the fourth and Current state the fifth. Evidence shows how far each answer holds.

Use the fifth question while work is still open, including a rollout in progress. A colleague should be able to find [where to resume and when to stop](04-working.md#continuing-without-the-author). The answers can already be in the ticket, repository, checks and review history.

## Principles

A person owns the result and remaining risk, directly or through an explicitly accepted policy for a bounded class. AI can build, critique, explain and gather evidence. Its confidence carries no authority. The team must be able to check the work, continue it and understand what it will affect. [Someone can explain it](01-flow.md#explain-it-back) in their own words, not only repeat what an agent wrote.

## The flow at a glance

Choose [practices](01-flow.md) that help answer the questions. Using an agent by itself creates no obligation to write a plan or hold a separate review.

| When you need to… | What others can rely on | Practices to choose from |
|---|---|---|
| Decide what to change | Agreed intent, boundaries and a way to tell whether it worked | [Explore](../sketch/README.md), discuss a concrete case, write a failing test, [plan](01-flow.md#kickoff) |
| Make a change | Work stays within authority and shared work can be [continued](04-working.md#continuing-without-the-author) | Pair, delegate within limits, [build iteratively](01-flow.md#build-loop) |
| Establish confidence | Actual scope checked and evidence covering the [reach](02-context-window.md#context-levels) and relevant failure modes | Tests, inspection, a [focused AI critique](01-flow.md#review-loop), [peer review](01-flow.md#human-review) |
| Accept and release | [Decision](01-flow.md#qed) on a specific version, evidence, remaining risk, release authority and a way to recover | Existing approvals, rollout plan, staged release |

See [profiles](05-profiles.md) for examples of team decisions. Required checks apply whichever method the author chooses.

## Where enforcement lives

Instructions and skills give guidance. Check the actual hooks, permissions, branch rules, required checks and sandbox settings. A platform setting can change who may approve or merge without a code change.

The guarantees below apply whenever their trigger is present, including urgent work. External rules and approved automation policies can add obligations. Where a topic file says *must*, *never* or *required*, it makes one of these guarantees concrete for a situation, such as a category or an automated step, and binds wherever that situation applies. A passage marked **Shared convention** binds the people and tools that rely on it, as a [shared convention](../shared.md#what-carries-authority). Everything else is recommended practice.

**Shared convention.** Link each applicable policy and control to its accountable owner. Use an existing directory or settings page when available.

| Never skipped when applicable | Trigger and owner | Enforcement and evidence |
|---|---|---|
| Authorized access, least privilege and contained effects | Before tool access, including exploration. Data and environment owners | Clearance for the material and receiving tool, restricted identity, isolated environment. Treat content as data. Apply access limits to index metadata too. |
| Integrity of controls and secrets | Every change. Repository and configuration owners | Required secret detection and protected settings. An authorized request and independent owner review for changes to checks, permissions or agent configuration. With the [solo setting](05-profiles.md#when-one-person-does-everything), the owner reviews personally. An agent cannot relax its own controls. |
| Actual scope and verification covering reach | Before acceptance. Change owner | Compare source or artifact differences with intent. Check affected behavior and dependencies. Record gaps and required results against the candidate. |
| Accountable acceptance | Before the merge or promotion that commits a change. Decision owner | Person accepts this version or an [approved class](05-profiles.md#merging-without-a-person) applies. Name and protect the gate out of any [pre-acceptance test branch or environment](03-testing.md#when-tests-are-implemented-and-run). Reconcile commitments with approvals and class records. |
| Continuity | When others depend on open work. Current owner | Reachable shared state, open risks, next action and owner. Test by asking someone else where to resume. |
| Bounded automation | Any unattended step. Automation owner | Enforced permissions, limits on retries, recorded results and fallback to a person. [AI test execution](08-ai-test-runs.md) also requires case-specific permissions and traces. |
| Authorized release and recovery | Before production. Release owner | [Production authorization](05-profiles.md#production-authorization) for the actual candidate, observation and recovery plan, including who can stop a rollout. |

Review changes to the enforcement mechanisms themselves as [AI setup](07-change-categories.md#9-changes-to-the-ai-setup).

Map these controls to the systems your team uses.

## Roles

| Role | Responsibility |
|---|---|
| **Developer** | Owns the change (the change owner), keeps it understandable, stays within agreed scope and can explain why the result is credible. Is its current owner until handing it over. |
| **AI builder** | When used, works within delegated scope and authority. Can explain, implement, test or draft the shared record. |
| **AI reviewers** | Optional unless required by policy. [Select for the question and available context](01-flow.md#review-loop). Their findings inform the decision. |
| **Decision owner** | Accepts a specific version and its remaining risk, directly or by accepting a class in advance. Often the developer for a small internal change. Where policy calls for independent approval, someone else **[decide per project]**. |
| **Release owner** | Authorizes deployment of a specific candidate, observes the rollout and can stop or recover it. May be the decision owner if they hold both authorities. |
| **Human reviewer** | When engaged, another person checks consequential claims and required areas against primary evidence. The decision owner may be a different person. |
| **Test function** | A QA team or part of the development team **[decide per project]**. Owns test scripts and permission manifests, reviews test plans, approves widened test permissions, sets test autonomy levels within the team's decisions. |
| **Automation owner** | **[decide per project]** for each automated step or class of changes. Keeps its definition and the setting that implements it, checks its sampled results, can switch it off, and names the fallback owner who takes over changes that drop out of it ([automating steps](05-profiles.md#automating-steps)). |
| **Approver / auditor** | Only where regulation or policy demands independent approval or audit evidence **[decide per project]**. |

Map these to your team. One person can hold several roles where policy permits; name who holds each one for a change.

## Starting assumptions

A person steering an agent needs enough understanding to recognize a wrong turn and explain the result. In an unfamiliar component, try a walkthrough, ask for alternatives or pair with someone who knows the constraints. If nobody can judge the result, bring in that expertise before acceptance.

## Adapt it to one real change

Walk through a recent change using the ticket, pull request, tests, and release process your team already uses. Note where someone had to guess the intent, find a dependency, reconstruct what was checked, or ask the author how to continue. Pick the parts of this guide that would have helped at those points.

- **A wording fix in an internal tool:** the PR description and linked checks and approvals can answer the questions ([example](examples/napkin-wording-fix.md)).
- **An API change with independently deployed clients:** the same questions lead to a list of affected clients, compatibility checks against deployed versions, and an agreed rollout order ([example](examples/rigorous-api-change.md)).

Choose the review depth, evidence, and decision owner per change ([profiles](05-profiles.md)). For a whole project adapted this way, see the [shipping hub example](../../examples/shipping-hub/README.md). Changes that aren't new features follow their [category](07-change-categories.md). The [Working template](templates/working.md) gives prompts to fold into existing tools. Revisit the choices as the team learns which checks catch real problems.

## Contents

| File | Read it for |
|---|---|
| [01-flow.md](01-flow.md) | Optional guided practice, review criteria and acceptance |
| [02-context-window.md](02-context-window.md) | What reviewers can see; context levels; the context statement |
| [03-testing.md](03-testing.md) | Test intent, three ways to execute checks, guiding rules |
| [04-working.md](04-working.md) | The record of a change and where records live; [template](templates/working.md) and examples ([napkin](examples/napkin-wording-fix.md), [rigorous](examples/rigorous-api-change.md)) |
| [05-profiles.md](05-profiles.md) | Settings, risk per change, automating steps and merging without a person, profiles, decisions per project |
| [06-measuring.md](06-measuring.md) | Whether the flow helps and where it is stuck |
| [07-change-categories.md](07-change-categories.md) | Changes that aren't new features, and data sent to AI tools |
| [08-ai-test-runs.md](08-ai-test-runs.md) | Letting AI execute tests safely |

**[decide per project]** marks a choice for the team. See [decisions per project](05-profiles.md#decisions-per-project).

**Start small.** Try the [five prompts](templates/working.md) on an open change. Ask a colleague to identify the next safe action without your chat. Keep what helped.
