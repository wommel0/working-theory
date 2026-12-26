---
name: analyze
description: Use to improve how a project or team works rather than one change, for example "our handovers keep failing", "reviews take too long", "what should we do differently?" or "are these delivery figures a fair baseline?". Starts from how a recent change really went and ends in a small trial. Also use to set up or change Working Theory in a project, such as its settings, solo work, or turning the skills off there.
---

# Analyze how a project works

Start from something that went wrong or took too long, look at just enough evidence, and end with a small trial the team can decide on. Nothing in the project changes except the analysis folder, until the team confirms an `adopt`.

Names such as `walkthrough` mean the file `steps/walkthrough.md` beside this one. Read a step only when you reach it. Paths in the steps, such as `./reference/conventions.md` or `./templates/scan.md`, are relative to this `SKILL.md`.

## 1. Find the entry

| Request | Go to |
|---|---|
| A question about figures supplied in chat | `baseline` › Advice in chat. No setup, no status file, no file access. |
| Turn the skills off or on in this project | [Below](#turn-the-skills-off-or-on). Nothing else to read. |
| Set up or change settings, or adjust the steps | `adopt`. No analysis needed. |
| “Do we still need this rule?” | Ask who uses the result and which failure it prevents. Suggest a smaller trial that can be undone, who can approve it and when to look again. Safeguards stay until an authorized change takes effect. |
| A new analysis, or “what should we improve?” | `start` |
| Resume, or “where were we?” | `start` › 2 |
| One named step, such as `scan` or `interview QA lead` | That step, after the access check below |

**Access comes first.** Before reading project material or saved results, follow `./reference/conventions.md` › "The analysis folder" and "Safety and data". Every step applies the consent recorded in the status file together with current project policy. If a step needs an analysis and there is none, run `start` first. Asking for a step is not consent to read more.

### Turn the skills off or on

The request is the permission. In `docs/working-theory/theory-settings.md`, set the line to `**Skills:** off` or `**Skills:** on` and leave the rest alone. If the file doesn't exist, create it with exactly this:

```markdown
<!-- theory-settings: v1 -->
# Working Theory settings

**Skills:** off
```

The skills then step aside in this project, for every agent, unless someone names one. Mention that Claude Code can also stop loading the plugin here with `claude plugin disable theory@working-theory --scope project`, or `--scope local` for one person.

## 2. Choose the next step

Take the smallest step that could answer the recorded question. The order is free, and most analyses need only two or three steps.

| Step | Use it when |
|---|---|
| [start](./steps/start.md) | There is no analysis yet, or scope or consent has to be checked or changed |
| [walkthrough](./steps/walkthrough.md) | A recent change can show where someone had to guess. Usually the best first step. A cleared description is enough. |
| [interview](./steps/interview.md) | Only people can fill the gap |
| [context-window](./steps/context-window.md) | Reviews miss things because the reviewer can't see them |
| [baseline](./steps/baseline.md) | A later comparison needs figures from before |
| [scan](./steps/scan.md) | A specific gap in project evidence, or a requested inventory. Needs file access. |
| [proposal](./steps/proposal.md) | The evidence is enough for a small trial |
| [adopt](./steps/adopt.md) | The team has decided to set something up |

## 3. After each step

Update the status file when authorized, then close with:
- **What we learned** about the question, and what stays unknown.
- **Next:** one recommended step and why.
- **Or:** an alternative, only when there is a real choice. Stopping is fine once the question is answered.

Continue on your own only within the recorded consent and the request. Pause before an interview, before consent would grow, for every decision that belongs to the team, and before `adopt` writes anything.

In a project with one person, keep it small: one walkthrough and a short proposal, or go straight to `adopt`. Skip questions about roles that person holds anyway.
