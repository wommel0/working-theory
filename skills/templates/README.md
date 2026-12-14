# Daily skill templates

**Template catalog 0.1.2**

Start with the [five prompts](docs/working.md) in a ticket or PR. For repeated tasks, install just the skills that help. A team can use a handover skill without adopting a new workflow.

## Which template for which step

| Template | Use it to… |
|---|---|
| [sketch-frame](sketch-frame/SKILL.md) | Frame an experiment, check safeguards and decide what to try next |
| [sketch-handover](sketch-handover/SKILL.md) | Share intended behavior, constraints, evidence and open questions |
| [proof-kickoff](proof-kickoff/SKILL.md) | Clarify intent, reach and verification. Draft a plan if useful. |
| [proof-working](proof-working/SKILL.md) | Keep a handover current and link decisions and evidence |
| [proof-improve](proof-improve/SKILL.md) | Get ranked improvement proposals from a fresh context |
| [proof-test-plan](proof-test-plan/SKILL.md) | Plan checks across affected components and identify gaps |
| [proof-review](proof-review/SKILL.md) | Get an AI critique tied to the version and available context |
| [proof-scope-check](proof-scope-check/SKILL.md) | Compare the diff with scope and flag weakened checks or protected changes |
| [proof-test-triage](proof-test-triage/SKILL.md) | Classify failures and propose test updates for review |
| [proof-human-review](proof-human-review/SKILL.md) | Focus a reviewer on material risks and distinguish advice from acceptance |
| [proof-qed](proof-qed/SKILL.md) | Check readiness for acceptance or release and record authorized decisions |
| [proof-context-map](proof-context-map/SKILL.md) | Create or update the architecture map |

## Installing

- The command-line installer copies the selected skills, dependencies, [settings](theory-settings.md) and relevant [documents](docs/README.md#where-they-go-in-a-project).
- The Working Theory adopt skill can tailor settings from an analysis, show differences with existing copies and offer optional integrations. Confirm destinations and changes before installation.
- For manual setup, copy each selected directory into the project-local skills directory your agent recognizes. Include the dependencies below. Copy `theory-settings.md` to `docs/working-theory/` and each required document to `docs/working-theory/templates/`. Adjust paths throughout if your project uses a different location.

Both installers include `proof-scope-check` for `proof-review` and `proof-human-review`. They add `proof-working` for Proof skills except `proof-context-map`, `proof-improve` and `proof-qed`. Both Sketch skills work independently.

## Three levels of adjustment

1. **Shared settings** cover roles, record format, context, review, testing and access. Only a decided permission covering the source and receiving tool can widen access. Keep proposals in the decision register.
2. **Skill instructions** contain `[adjust]` markers for project commands, review criteria and output. The [reviewer brief](proof-review/SKILL.md#reviewer-brief-adjust) lives in the skill.
3. **Document templates** control the local records and text prompts, including the [improvement brief](docs/improvement-round.md). Reuse existing formats where they meet the need.

Use [outcomes](../theory/proof/06-measuring.md#how-to-use-them) to tune review criteria, proposal types and record sections. Keep required controls until their owner changes them.
