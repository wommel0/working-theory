# What we agree on and what people choose

Two people on the same team can work quite differently. One wants a plan, explanations and frequent feedback. Another starts with a failing test and asks an agent to work independently within agreed limits. The same person might choose either approach depending on how well they know the system.

**Before making a practice compulsory, ask what would go wrong if two colleagues worked differently, met the same obligations and provided equally good evidence.** If nobody can name a consequence, offer the practice as guidance. Ask the same question regularly about rules already in place.

Sometimes the order matters. Checking where data may go after sending it is too late. Coordinating a breaking change after a consumer has deployed can be too late too. Keep the sequence where it prevents harm or fulfils a binding obligation.

## Why it is called a working theory

In 1985 Peter Naur described [programming as theory building](https://pages.cs.wisc.edu/~remzi/Naur.pdf). What matters most about a program is the understanding its people share. They can explain why it is the way it is, and judge how it can change. Code and documents carry only part of that.

Agents make the gap easier to miss, because code can now arrive faster than understanding. Margaret-Anne Storey calls the two losses [cognitive debt and intent debt](https://arxiv.org/abs/2603.22106): a team no longer shares an understanding of its system, or the reasons were never written down. Tests can pass in both cases.

This guide works on both. The [Working](proof/04-working.md) keeps intent and decisions. [Explaining it back](proof/01-flow.md#explain-it-back) shows whether someone still understands the result. A generated summary can help with either, but it can't do the understanding.

## What carries authority

| Kind | How to recognize it | Example |
|---|---|---|
| **Requirement** | A binding obligation or a safeguard the project relies on. Name its source, when it applies, who owns it and how it is enforced or verified. | Only cleared data may reach an AI tool. An access policy enforces that limit before the tool reads the data. |
| **Shared convention** | Other people or systems depend on a predictable meaning, location or layout. Agree on the smallest useful part and change it with its users. | A review request puts the intended effect, evidence, gaps and question in a familiar order. |
| **Recommended practice** | A useful starting point. People can choose another effective approach without asking permission. | Start with a short plan, try two prototypes, ask for a fresh critique or work through a test together. |

Keep requirements few. A template, example, model preference or suggested meeting does not create one. The steps in [Sketch](sketch/README.md) and [Proof](proof/01-flow.md) describe ways to work. A team can combine or rearrange them while preserving applicable safeguards, evidence and approvals. [Proof's non-skippable rules](proof/README.md#where-enforcement-lives), binding policy and the conditions for any automation in use still apply. A project may need a stricter procedure in a specific area. State where and why.

## Who decides

In a small team the same people may hold all three responsibilities. In a larger organization, keep each decision close to the people who understand its consequences.

| Responsibility | Decide here | Leave room for |
|---|---|---|
| **Organization** | Which obligations and risk limits apply across teams, who can grant exceptions, what evidence must be retained and what overview is needed. Provide common controls where useful. | Teams choosing how to meet those obligations within the permitted tools and environments. |
| **Team or service owner** | Translate the requirements into local checks, owners and release rules. Agree on shared records with their readers and coordinate contracts with affected teams. | Individuals deciding how to explore, build, learn and prepare evidence. |
| **Individual** | Choose the working method, amount of AI help, personal prompts and when to ask for coaching. Keep work understandable and raise conflicts or gaps. | Colleagues using other methods under the same rules. |

For example, the organization requires an independent production approval tied to what ships. One team uses a release approval covering a batch of image digests. Another uses a peer approval tied to one immutable build where policy permits. Both can show who approved what. Neither needs to prescribe how developers prompt their agents. If the policy specifies a particular sign-off, the team implements it or takes a proposed alternative to its owner.

## Choose a route

Pick the lightest way of working that still answers the open questions. Change it when the work shows something new.

| Situation | Try |
|---|---|
| Small and clear, such as a simple bug or a few dependency updates | Change it, check it, and let the commit or PR be the record |
| Clear, with more reach or several parts | [Proof](proof/README.md), with the practices that fit the risk |
| Open what to build, or something people must try before they can judge it | [Sketch](sketch/README.md) first, then Proof for what holds |
| Nothing exists yet | Settle the purpose, the decision owner and data clearance. Then sketch the most important open question. |

Size alone doesn't decide. A one-line configuration change can need a staged rollout, and a large refactoring with a clear goal needs no sketch. Ask what is still undecided, how far the effect reaches and [how finished](proof/05-profiles.md#how-finished-it-has-to-be) the result has to be.

## Personal preferences

Set preferences in a conversation or private tool settings. No questionnaire or shared personnel profile is needed. A developer can ask for more help on one change and less on the next. Examples of instructions that work together:

> In an unfamiliar service, show me an example and a failing case. Explain the trade-off before editing. Challenge my assumption about the client.
>
> For the other repositories, work independently within scope. Tell me when you find a conflicting requirement, need wider access or are repeating a failed approach. Give me the evidence and one decision at a time.

Choose when to plan, pair, request feedback, compare alternatives or pause for explanations. Keep private preferences separate from shared agent configuration. A personal instruction cannot grant access, alter required checks or turn a request for advice into permission to act. When a preference conflicts with a rule, follow the rule and explain the conflict. If the authority is unclear, pause the affected action and ask its owner.

## What others need to see

**Start with decisions a colleague could miss without your conversation.** Distinguish what was agreed from what someone suggested. A sentence or link can answer a question. Expand where a dependency, risk, decision or obligation needs explanation. Keep the current blocker and next action visible. Link evidence where it lives.

| Reader | Minimum useful information |
|---|---|
| Someone acting on an exploration | Question, observation, decision and uncertainty, within [Sketch safeguards](sketch/README.md#safeguards) |
| Someone continuing or reviewing work | [The Working](proof/04-working.md) in a predictable order. Intent, Scope, Current state, Evidence, Decision. Existing fields and links count. |
| A decision owner | Actual effect, remaining exposure, evidence for the version and the judgment requested. Show acceptance and release separately. |
| A team or organization | What is in progress, blocked or awaiting a decision, which components depend on it, who can act and where to look. Aggregate across teams only what the audience needs. |

Derive the overview from shared records. Flag stale or unknown state. Keep private sessions private, respect source access limits and avoid individual activity scores. A team can change a layout with its readers. Check that old decisions remain readable and tools still find the affected work.

## Regularly simplify the way of working

Use an existing retrospective or service review at a rhythm the team chooses. Also revisit a practice when a handover fails, a new tool changes the work, or an incident exposes a gap. A recent change and one question are enough to start.

**What could we remove tomorrow without making someone else's work harder or losing a protection we need?**

1. Pick a step, field or approval. Ask its reader or owner which decision it changed or which failure it prevents. A rarely triggered safeguard may still matter.
2. Try a smaller way to meet that need. Remove duplicate reporting, generate a field from CI, or turn a local preference into optional guidance. Refer changes to a binding rule to its owner. Keep it in force until an authorized change takes effect.
3. At the next review, check a comparable change. Did total effort fall, including review and handover? Could someone else continue safely? Did quality and required evidence hold? Keep, adjust or reverse the trial.

**A skill earns its place when it improves an outcome, saves effort or prevents a consequential mistake.** Compare a recent use with the same task using the prompts alone. Include time spent checking or correcting the output. If only newcomers benefit, offer it as coaching. Retire an unused default while keeping the underlying controls.

For example, if reviewers always open the CI run, try replacing a copied test table with the link and a short note on gaps. If a reader can no longer identify which version ran or what was skipped, restore that information. Update shared templates and agent instructions together. Keep earlier records readable.

Use [outcome measures](proof/06-measuring.md) to check whether the change helped.
