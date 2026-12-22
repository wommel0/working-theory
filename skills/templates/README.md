# The change skill and its steps

**Template catalog 0.2.0**

Start with the [five prompts](docs/working.md) in a ticket or PR. For help along the way, use the [change skill](../skills/change/SKILL.md). It picks a route that fits the situation, carries out the steps and suggests what comes next. It reads a step only when it is needed, so a small fix never loads the review or release guidance.

Ask for a single step at any time, for example `/theory:change review`. A team can use one step, such as the handover, without adopting the rest.

## Which step for what

| Step | Use it to… |
|---|---|
| [sketch-frame](../skills/change/steps/sketch-frame.md) | Frame an experiment, choose a branch or folder for it, check safeguards and decide what to try next |
| [sketch-handover](../skills/change/steps/sketch-handover.md) | Share intended behavior, constraints, evidence and open questions. Decide which sketch code to keep, rework or rewrite. |
| [proof-kickoff](../skills/change/steps/proof-kickoff.md) | Clarify intent, reach and verification. Draft a plan if useful. |
| [proof-working](../skills/change/steps/proof-working.md) | Keep a handover current and link decisions and evidence |
| [proof-improve](../skills/change/steps/proof-improve.md) | Get ranked improvement proposals from a fresh context |
| [proof-test-plan](../skills/change/steps/proof-test-plan.md) | Plan checks across affected components and identify gaps |
| [proof-review](../skills/change/steps/proof-review.md) | Get an AI critique tied to the version and available context |
| [proof-scope-check](../skills/change/steps/proof-scope-check.md) | Compare the diff with scope and flag weakened checks or protected changes |
| [proof-test-triage](../skills/change/steps/proof-test-triage.md) | Classify failures and propose test updates for review |
| [proof-human-review](../skills/change/steps/proof-human-review.md) | Focus a reviewer on material risks and distinguish advice from acceptance |
| [proof-qed](../skills/change/steps/proof-qed.md) | Check readiness for acceptance or release and record authorized decisions |
| [proof-context-map](../skills/change/steps/proof-context-map.md) | Create or update the architecture map |

## Installing

- The Claude Code plugin includes the skill as `/theory:change`. No project copy needed.
- The command-line installer copies `theory-change` with all its steps, the [settings](theory-settings.md) and the [documents](docs/README.md#where-they-go-in-a-project). Use it for other agents, or when the team wants its own copy to adjust.
- The `adopt` step of the [analyze skill](../skills/analyze/SKILL.md) can tailor settings from an analysis, show differences with existing copies and offer optional integrations. Confirm destinations and changes before installation.
- For manual setup, copy the [skill folder](../skills/change/SKILL.md) with its `steps/` into the project-local skills directory your agent recognizes. Copy `theory-settings.md` to `docs/working-theory/` and the documents you want to `docs/working-theory/templates/`. Adjust paths throughout if your project uses a different location.

Use either the plugin's skill or a project copy. With both, the agent sees two skills for the same task.

### Replacing the separate skills

Up to catalog 0.1.2 each step was a skill of its own, such as `.claude/skills/proof-review/`. The installer leaves those folders alone.

1. Compare them with the new steps and carry over your own changes, especially at `[adjust]`. With the plugin, adjusted steps need a project copy.
2. Install `theory-change` or use the plugin, then remove the old folders.
3. Update agent instructions that name the old skills. Add Maturity and the Sketch locations to your [settings](theory-settings.md#building).

## Three levels of adjustment

1. **Shared settings** cover roles, record format, context, review, testing and access. Only a decided permission covering the source and receiving tool can widen access. Keep proposals in the decision register.
2. **Steps** contain `[adjust]` markers for project commands, review criteria and output. The [reviewer brief](../skills/change/steps/proof-review.md#reviewer-brief-adjust) lives in the skill.
3. **Document templates** control the local records and text prompts, including the [improvement brief](docs/improvement-round.md). Reuse existing formats where they meet the need.

Use [outcomes](../theory/proof/06-measuring.md#how-to-use-them) to tune review criteria, proposal types and record sections. Keep required controls until their owner changes them.
