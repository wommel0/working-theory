---
name: interview
description: Interview a project stakeholder for a Working Theory analysis about obligations, decisions and friction the artifacts cannot show.
---

# Interview: what the artifacts can't show

Resolve resource paths below relative to this skill’s `SKILL.md`.

Use the stakeholder role supplied in the request, if any.

## Before you start

1. Read `../../reference/conventions.md`.
2. Find and read the status file, plus whichever of these exist in the analysis folder:
   - `01-project-scan.md`, especially "Questions for the interview";
   - the walkthroughs' open questions;
   - an existing `03-project-context.md`.
3. Use `./questions.md` and the theory sections it cites as references for the chosen topics.

## 1. Plan the session

1. **Who is answering?** If no role was given, ask for it. The user may be answering for themselves.
2. **Start from the current change or trial.** Ask the few questions this role can answer that would alter the next step. Include applicable obligations, test environments and data clearance where unresolved. Use the wider bank for topics the team wants to cover in depth.
3. **Use existing evidence.** Confirm a finding only when the answer matters to a decision. Start with about three to five questions and stop when you have enough to guide the trial.

## 2. Ask

- Ask in themed batches.
  - Where the answer is one of a few options, offer those choices through the available question interface or in chat. Examples include test timing (alongside the code / after review / after deployment), test data (synthetic / masked / copies of production / mixed) and release approval (team / release manager / change advisory board).
  - Ask open questions plainly, and suggest a default where it helps.
- "Don't know" is a fine answer. Ask who would know, and record the question as open with that suggested owner.
- Don't push for confidential details. "There are rules for X, owned by Y" is enough for the analysis.
- If an answer contradicts a scan or walkthrough finding, say so neutrally and record both.

## 3. Record

Write or update `03-project-context.md` from `./template.md`.
- **Consolidated view:** one table per theme.
  - Each answer is labeled **reported**, with the role and date.
  - Each row names the concept element it informs (the **Informs** column in the bank).
- **Contradictions:** different answers from different people stay side by side until someone resolves them.
- **Sessions:** append a dated entry per session, with the role and the themes covered, in a few lines.
- Reported numbers, such as "reviews take about two days", are perceptions. The baseline measures them where it can.

## Finish

Update the status file:
- Set the step to "in progress" or "done", with a note on the roles interviewed so far.
  - It is done once the questions needed for this trial have answers or named owners. For a wider analysis confirm the coverage the team agreed to.
  - Further sessions with other roles can follow at any time.
- Copy unresolved questions, with their suggested owners, into "Open questions".

Recommend `proposal` when a concrete example and these answers support a trial. Otherwise identify the gap and suggest the smallest step that could close it.
