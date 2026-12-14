---
name: baseline
description: Interpret a supplied summary in chat or establish a repeatable baseline from reports and recent changes. Explain coverage and plan how to measure again.
---

# Take a baseline

Help the team answer one question about a practice it might change. Leave enough detail for a colleague to repeat the measurement after the trial.

## Advice in chat

For a summary supplied in chat or a question about comparisons, use only the cleared information provided. Skip setup, status discovery, tool calls and file updates.

If asked to read a saved baseline, first apply “Finding the status file” in `../../reference/conventions.md` relative to this skill. Verify saved-output access for this recipient and current policy before reading the baseline. If access cannot be established, ask for a cleared summary. Keep advice read-only.

In either case apply the counting and event definitions below. Treat supplied figures as reported. Explain coverage, gaps and how to repeat the comparison. Leave unverified calculations pending. Stop here.

For a request to collect evidence or save a baseline, follow the analysis steps below within the requested scope.

## 1. Find the decision

Resolve resource paths below relative to this skill’s `SKILL.md`.

Read `../../reference/conventions.md` and `../../reference/evidence-sources.md`. Find the analysis status file and check consent for each repository before accessing project material. Read `../../theory/proof/06-measuring.md` and any available walkthroughs and interview notes.

Start with a difficulty someone actually encountered. For example, would assigning a reviewer at kickoff shorten the wait for feedback? Choose the smallest set of measures that would affect that decision. Include a way to notice costs shifting to someone else, such as reviewer time or rework. Keep reported impressions separate from measured results.

## 2. Choose the evidence

- **Choose what to count before sampling.** For review wait or merge checks, count each PR or MR once by repository and number. For delivery time, group linked PRs or MRs across repositories by the shared Working or confirmed change ID. Three PRs for one accepted change give three potential review waits and one delivery. If the links are uncertain, report the gap and keep PR figures separate.
- **Reuse an existing report first.** Look for a team dashboard, saved query, CI summary or earlier baseline. Check its definitions, filters, date range and coverage. Ask for a cleared summary or export when the source is outside consent. Platform consent covers read-only GitHub or GitLab access for the named repositories. It grants no access to separate dashboards or ticket systems. With `history` consent, only git figures such as merges and reverts are available; timing and review measures need platform data or an export. With less, work from supplied summaries or write only the plan below.
- **Sample when the report leaves a gap.** Choose the population and selection rule before looking at outcomes. For example, sort eligible PRs by merge time or changes by acceptance time within each of the last four complete weeks. Break ties by ID. Take the first, middle and last, using the earlier middle for even counts and dropping duplicates. Check whether the sample covers the relevant components and change types. Keep repositories and human and bot authors separate where their work differs. A group with fewer than about 10 usable records gives examples, not a trend.
- **When evidence is unavailable**, record what is missing and propose a small sample someone with access can take. Name a suggested owner by role, frequency and where to keep the result. A useful baseline can consist of this plan alone.

Request only the fields needed. Keep raw exports in the temporary folder described in the evidence guide and remove that folder when done. Retain only anonymized results and permitted source references.

## 3. Define what counts

Use the project's definitions and write down the events, time zone, units and exclusions. These distinctions matter when interpreting the result.

| Question | Evidence to check |
|---|---|
| How long does delivery take? | Use agreed intent and recorded acceptance. Label creation to merge as a proxy. Use merge as acceptance only if the team confirms they coincide. |
| Where does work wait? | Separate preparation, waiting for the first human response and later rounds. State which events qualify. Take a dated snapshot of open work to see the current queue. |
| Did a commitment have valid acceptance? | At the delivery merge or equivalent promotion, check the candidate for an authorized decision or coverage by an approved class. Keep pre-acceptance integration activity outside this count. Separate confirmed exceptions from unknowns. |
| What caused rework? | Sample the reasons for another round. Later commits can include rebases. Compare similar changes and use recorded AI involvement only when relevant and permitted. |

## 4. Calculate and verify

Use the report's figures directly when they answer the question. Otherwise run a small read-only query or use a spreadsheet formula or local calculation on cleared data. Never estimate statistics by reading rows in chat. If you cannot run or verify a calculation, give the method and mark the result pending.

Check for failed requests, truncated pages, duplicates and missing fields. For each measure, show usable and eligible counts in the same unit and explain gaps. Keep unknown values separate from zero. Spot-check a few results against the source, including a missing or unusual case when available.

### Example of measuring review wait

For five sampled merged PRs, use one spreadsheet row per PR. Enter UTC dates and times as spreadsheet values.

1. Put the first review request in A and the first subsequent human review before merge in B. Exclude the author's own reviews. Leave unavailable timestamps blank.
2. In C2, enter `=IF(AND(COUNT(A2:B2)=2,B2>=A2),24*(B2-A2),"")` and fill down to C6 for elapsed hours. The formula leaves a row blank when a timestamp is missing or the events are out of order. Check blank rows against the source.
3. Use `=COUNT(C2:C6)` for coverage and `=MEDIAN(C2:C6)` only if there are usable pairs. If two requests lack timestamps, report the median for three of five and name the gap.

Check the open queue separately. The merged sample leaves out PRs still waiting for a reviewer.

## 5. Leave a repeatable result

Write `05-baseline.md` using `./template.md`. Record the report or query, exact filters, sampling rule and calculation. State what the evidence supports, what remains uncertain and when to repeat the comparison. Preserve earlier results and flag changes in definitions or work mix. Treat volume and AI involvement as context only.

Update the analysis status and recommend the next step, usually `proposal`. If a gap would change the recommendation, identify the smallest piece of evidence that would resolve it.
