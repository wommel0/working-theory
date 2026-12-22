# A Working Theory of Change

**Working Theory** helps people explore ideas and deliver software with AI. People can choose how they work. Colleagues need to be able to understand the result, verify it and take over.

## Start with one change

Open the ticket or pull request. **What would a colleague miss if your conversation disappeared?** Fill the gaps with a sentence or a link for each relevant question. The [Working template](theory/proof/templates/working.md) turns them into prompts.

1. **Intent** — What should change, for whom, and how will they tell?
2. **Scope** — Who depends on it? What was agreed and what must stay the same?
3. **Current state** — Where can someone resume? Who can act next? Which ideas are still proposals?
4. **Evidence** — What was checked on this version? What remains uncertain?
5. **Decision** — Who can accept the result and remaining risk? What has been accepted or released?

Together these answers form [the Working](theory/proof/04-working.md). Compare a [wording fix](theory/proof/examples/napkin-wording-fix.md) with a [coordinated API change](theory/proof/examples/rigorous-api-change.md). The [shared principles](theory/shared.md) explain which decisions belong to individuals, teams and organizations.

## Choose a starting point

| I want to… | Start here |
|---|---|
| Understand a large existing solution | [Trace one operation across components](theory/proof/02-context-window.md#getting-oriented-in-a-large-solution). See the [multi-repository commands](skills/README.md#one-solution-with-many-components) and a [worked guide](examples/shipping-hub/project.md). |
| Know which way of working fits | [Choose a route](theory/shared.md#choose-a-route) compares a direct fix, Sketch and Proof. With tools, the [change skill](skills/README.md#guide-a-change) picks one and suggests each next step. |
| Find out what to build | [Sketch](theory/sketch/README.md) covers experiments, feedback and the [Sketchbook](theory/sketch/templates/sketchbook.md). |
| Deliver a change | [Proof](theory/proof/README.md) covers [applicable requirements](theory/proof/README.md#where-enforcement-lives), [review and acceptance](theory/proof/01-flow.md) and [profiles for different risks](theory/proof/05-profiles.md). |
| Hand work over or pick it up | [Continue without the author](theory/proof/04-working.md#continuing-without-the-author) covers what to leave behind and how to pick work up. With tools, draft a handover [in chat](skills/README.md#try-one-change) or [resume from local evidence](skills/README.md#pick-up-a-change). |
| Adapt the practices to a project | Try [two small changes to a handover](examples/dispatch/README.md), explore [a multi-repository team's decisions](examples/shipping-hub/README.md) or [walk through a recent change](theory/proof/README.md#adapt-it-to-one-real-change). |

All tooling is optional. [Agent skills](skills/README.md) help with onboarding, daily work and [project analysis](skills/README.md#the-analysis).

## Maintaining this repository

- Add new Proof topics as numbered files and update the [contents](theory/proof/README.md#contents). When renaming headings or bold labels, update skill citations too.
- After editing `theory/`, run `make bundle` and then `make check`, which also checks relative links, images and anchors. See [skill maintenance](skills/README.md#maintaining) for generated files and release checks.
- For changes to skill behavior, try the [short review cases](tests/skill-scenarios.md).
