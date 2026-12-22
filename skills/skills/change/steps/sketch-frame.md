# Sketch: frame the question, decide after each round

<!-- Working Theory skill template 0.2.0 · based on Sketch v0.1.0: The loop, Where the sketch lives, Safeguards, Roles. Adjust the parts marked [adjust]. This file is agent configuration: changes are reviewed like code. -->

Use the idea or Sketchbook identified in the request.

**Settings:** read `docs/working-theory/theory-settings.md` **[adjust]**, sections The Working (Sketchbooks location), Roles, Sketch, Data sent to AI tools.

**Before accessing project material**, apply the [access rules](../SKILL.md#access).

**Document templates:** in `docs/working-theory/templates/` **[adjust]** (settings › Document templates): `sketchbook.md`, `feedback-session.md`. Use only what helps. Reuse existing fields and fall back to the prompts below.

Build early, iterate in small steps, decide after each step. Plan the question, not the solution. Stopping is a result too.

## 1. Look for earlier work

Search the Sketchbooks (settings › The Working › Sketchbooks) and recent Workings for the same idea. Earlier explorations, including stopped ones, show what was tried and why it was dropped.

## 2. Frame the question for this round

Write these with the idea owner, in a few lines:
- **The idea:** what problem or opportunity, for whom, in the idea owner's words.
- **The question:** what this round should find out.
- **Who can answer it:** the cheapest source that can.
  - The developer trying it, or an authorized AI improvement round (`proof-improve`): how it should work.
  - Colleagues from operations, security, support, or sales: what it means for them.
  - Users or customers: whether it's worth having. For back-end work, the users are the consuming teams.
- **What answer would make us stop or change direction.**
- **Early lookers:** anyone who should see it while it's still cheap to change. Their concerns are input, not approval steps.
- **Time box** for the round (settings › Sketch). If a version takes much longer, the question is probably too big.

Keep it high level. Scope, architecture, and test plans come later, in Proof.

## 3. Check the safeguards

**Always:**
- isolated from production systems and data;
- synthetic or anonymized data;
- no production credentials;
- external services stubbed or sandboxed.

**When others use the prototype:**
- clearly marked as a prototype;
- no real customer data unless agreed and protected;
- consent for recording feedback sessions, and a retention rule;
- a clear end: it's switched off when the exploration closes.

Which customers may be involved this early, under which agreements, and how long recordings are kept: settings › Sketch. Without a decided value there, show the prototype only inside the team. Settings › Data sent to AI tools decides what may reach the AI tools.

## 4. Decide where the sketch lives

| Situation | Place |
|---|---|
| The question needs the existing product, and the project uses git | **A branch,** for example `sketch/<slug>`. Change the product in place. Don't copy it into a folder. |
| The question can be answered apart from the product | A folder such as `prototypes/<slug>/`, or a page or mock outside the code |
| No version control | A copy of what the question needs, outside the product |

For a branch:
- Start from the current main branch and note the starting commit. If there are uncommitted changes, ask what should happen to them. If other work continues meanwhile, offer a separate worktree.
- Commit each round when authorized, so that rounds can be compared and undone.
- A branch separates code, not effects. The safeguards above still apply. Check whether pushing it would trigger a deployment or use shared data.
- Keep the Sketchbook where it survives the branch, for example on the main branch, and name the branch in it.
- Never merge the branch as it is. `sketch-handover` decides what moves on.

If someone wants to open it elsewhere, such as on a phone, check settings › Sketch for where a prototype may run and who may open it. Without a decision, ask first.

## 5. Build, then collect feedback

- **Build variants when the question is open:** two or three often teach more than one polished version. Build only as many as the people deciding can actually compare.
- **Keep feedback close to the source.** Link session notes, transcripts (with consent), and usage traces. AI summaries are fine, but keep the raw material linked: summaries smooth over the surprising parts.
- **Plan and note sessions with `feedback-session.md`.** It includes invitation, recording-consent, and prototype-notice texts to adjust **[adjust]**.

## 6. Decide, and record it

**First compare the feedback with the question.** Did this round answer it? Is it still the question? Feedback often answers another one, such as how it looks instead of whether it works. Say so, and let the owner choose which question comes next.

After each round, the decision owner (settings › Roles: the developer for solo explorations; the named owner when customers or larger investments are involved) decides:
- **next iteration;**
- **new question** or change of direction;
- **stop:** record why, and switch the prototype off;
- **hand over** to Proof with `sketch-handover`, which also reviews the code worth keeping.

Private trial notes can stay personal. For shared outcomes use the ticket or `sketchbook.md` to capture Question, Observation, Decision and Uncertainty. When someone else continues, include a reachable version and the next question. Start with one line per answer. Add detail for limits that change the decision or safeguards someone must carry forward. Link the observation once. No round log required.
