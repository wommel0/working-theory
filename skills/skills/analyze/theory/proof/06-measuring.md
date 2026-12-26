[← Proof](README.md)

# Measuring whether the flow helps

## A starter dashboard

Choose the few measures that answer the team's question. Start with time to acceptance, the wait for review and any queue, commitments outside policy, post-release defects, and AI cost where relevant.

## A small set of measures

| Question | Measure and source | What to revisit |
|---|---|---|
| Is delivery faster? | Median and slowest fifth from agreed intent to acceptance. Use ticket or Working decisions. | Look at change size, rework and where work waits. |
| Where does work wait? | Split the elapsed time at first review request, first human review, acceptance and release. Use PR, ticket and deployment timestamps. Sample open review queues and compare arrivals with completions. | Move work to where review capacity exists, split large changes or improve context at kickoff. Use per-reviewer data to see load and capacity. |
| Is the handover cheaper? | Sample author preparation, reviewer time and successor effort. Note which findings mattered and which reviews exposed unexpected reach. | Drop unused fields, improve the [Context Window](02-context-window.md), or generate facts already available from the source. |
| Do decisions cover what was committed? | Audit delivery merges and promotions against approvals or class coverage and compare required checks with the candidate's results. Count confirmed exceptions and unknowns separately. | Fix the bypass or the gap in evidence. |
| Does quality hold after release? | Count released changes with a linked defect or incident in a fixed observation window. Divide by comparable released changes that have had the full window. Use deployment, incident and Working records. Compare by grade or automation class where counts allow. | Investigate material changes. Record the sample size and suspend an unattended class whose observed defect rate rises pending review of its criteria. |
| Is an automation ready to keep? | Count dropouts by reason, expedited work completed by deadline, reversals of sampled AI verdicts, and verdict changes on the [reference set](07-change-categories.md#9-changes-to-the-ai-setup). Pick the relevant signal and record its coverage. | Tighten eligibility or checks, fix noisy verdicts, or return the step to a person. |
| Is AI saving effort? | Sample work accepted, corrected or abandoned, including failed runs. Compare AI spend per accepted change and time in building, reviews and repair with the effort saved. | Improve context or narrow the kind of work delegated. |

## The agents' share of the work

Segment results only when it answers a question and collection is permitted. For example, compare similar human-led, assisted and agent-led changes using existing metadata or an optional “AI tools/models” field. Keep unknown involvement visible. PR counts, lines changed and adoption figures can describe the work mix.

## How to use them

Take a baseline before changing a practice. Keep the same event definitions, population and sampling rule next time. Compare similar changes and report how many records had usable evidence. A few sampled changes per week can be enough to decide what to try next.

Read time to acceptance and time after review request together. If the second falls while the first stays flat, check whether preparation or rework moved earlier. At a [regular review](../shared.md#regularly-simplify-the-way-of-working), ask a colleague to find the tested version, explain a constraint and identify the next safe action without asking the author. Include their effort in the comparison.

**[decide per project]** Choose the measures, any permitted segments, who reviews them and when.
