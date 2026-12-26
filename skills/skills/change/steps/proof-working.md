# The Working

Use the requested entry. If none is specified, use the conversation to identify what changed since the last update.

**Settings:** The Working, Profile, Roles (decision owner), and AI review (confidential findings).

**Document templates:** `working.md`, `pr-description.md`.

**Start with decisions the diff cannot show.** Preserve who decided what, why and any rejected approach a successor might retry. Keep proposals separate from agreed next actions. When interpretations differ, give one example that exposes the difference. Use the existing five answers below.

## Handover

For “Lee takes over tomorrow”, draft a note someone can paste. Stay in chat unless asked to save it. It works from supplied text alone, without project access. Use the five sections below in their order and leave out what adds nothing.

- **First, what can they actually reach?** Compare the shared version with local edits and new files. Say plainly if work exists only on this computer, or if a check ran on another version.
- **Agreed or only proposed?** Name who decided. A requester or recipient has no implied right to accept.
- **What did you learn that the code doesn't show?** Rejected approaches, constraints, a case where two readings differ.
- **One next step** with its owner, and the question still open.

Never invent links, results, owners or approvals.

## Where it lives [adjust]

Use the shared PR or ticket by default. A project may choose a repository file such as `docs/changes/<id>.md` instead. Link both ways. Keep final acceptance in the host when editing the record would change an approved artifact. Locations include
- **A section of the PR description,** between `<!-- working:start -->` and `<!-- working:end -->`. The PR commands replace the whole description, so:
  1. read the current one (`gh pr view <n> --json body -q .body`, or `glab mr view <n> -F json` and its `description`);
  2. replace only the text between the markers, adding the markers if they're missing;
  3. write the full description to a temporary file, and update with `gh pr edit <n> --body-file <file>` or `glab mr update <n> --description "$(cat <file>)"`.

  Others can see this, so show the changed section and ask before every update.
- **The ticket,** as a comment or a field. Without a CLI, the developer pastes it in.

Try finding the record by topic from the usual entry point. For a repository handover, propose one topic link in the agreed local index. Add or repair it only when the request covers the index. Reuse an existing link and check its target. Keep changing status in the record. If limited to one file, drafting only, or the index is outside scope, supply the exact proposed link instead. Respect visibility limits and obtain authorization before external updates.

Where the team uses `pr-description.md`, follow the project copy in the PR description:
- with the record in a file, the PR links to it;
- with the record in the PR, it sits between the markers.

## Five sections, one shared view

Use `working.md` as a reading order. A ticket field, PR description or linked check can already answer a prompt. Reuse it. Keep consequential decisions, evidence and approvals in their history. Never require a private transcript, separate plan or iteration diary. Start with one sentence or link per answer, like the example in the template. Use extra detail for dependencies, risk, traceability, rollout or review obligations. Leave each fact in one place. Keep the blocker and next action visible even when the evidence is linked.

| Entry or alias | Update |
|---|---|
| `init` | ID, components, owner, status, date, Intent (reason, desired effect and test intent) and Scope (affected parties and boundaries). Name a special policy or class when applicable. |
| `summary`, `open-point` | Current state. Reachable version, unresolved work and who can safely act next. Preserve agreed constraints under Scope. Label undecided proposals and identify who can settle them if known. |
| `iteration`, `decision` | Only for a consequential change. Refresh the affected answer and preserve the decision and reason. Skip routine iteration notes. |
| `review`, `test` | Evidence. Actual scope, required checks and reviewers vs. results for this version, including material findings, gaps and owners. Say who reviewed: a person, the owner, AI only or nobody. Link detailed runs, context, traces and approved deferrals where applicable. For `test`, also keep the test intent current in Intent. |
| `qed` | Decision. For versioned files, use a stable link to the host before final review. Put the actual decision, authority, risk, version, date, rollout, recovery, stop authority and approval in the host or deployment record. Never invent a decision. |

For a pause, handover or automation fallback, check whether a colleague could continue without private chat. When permitted, compare the shared version with staged, unstaged and untracked work. Identify missing files and which version the checks covered. Flag failed approaches that matter. Refresh obsolete next steps. Keep existing accepted records intact.

## Rules

- **Check the request before handing back.** Account for each requested document or update. A requester, ticket or recipient alone establishes no acceptance authority. Distinguish an unavailable result from a check known to be unrun.
- **Keep the current view accurate.** Refresh changing answers. Preserve decisions, approvals, required evidence and reasons for changes through the source history. Correct historical mistakes visibly.
- **Concise.** Summarize and link to commits, the PR review, and CI runs. Don't paste logs or transcripts.
- **Mechanical parts come from tool data.** Derive diff scope and results from the source. Record model metadata, such as an "AI tools/models" header line, only where needed and permitted.
- **Respect the agreed scope.** Draft in chat unless authorized to write. An explicit request to save or keep a local handover current covers the requested updates within scope. Follow project confirmation rules **[adjust]**.
- **Nothing sensitive.** No secrets, and no personal data beyond the names or roles the team already uses.
- **Open security findings stay out of readable records.** Where the record or PR can be read beyond those who may know, write only that a security finding is open and who owns it. The detail goes to settings › AI review › Confidential findings.
- **Notice dead sections.** If a section stays empty or reviewers routinely skip it, say so: check with its reader whether it can be generated or dropped without losing evidence or shifting work.
