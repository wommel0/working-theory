# Hand over an exploration to Proof

<!-- Working Theory skill template 0.2.0 · based on Sketch v0.1.0: Hand over to Proof. Adjust the parts marked [adjust]. This file is agent configuration: changes are reviewed like code. -->

Use the Sketchbook identified in the request.

**Settings:** read `docs/working-theory/theory-settings.md` **[adjust]**, sections The Working, Building (maturity) and Roles.

**Before accessing project material**, apply the [access rules](../SKILL.md#access).

**Document templates:** in `docs/working-theory/templates/` **[adjust]** (settings › Document templates): `sketchbook.md` (Decision and Uncertainty). Use only what helps. Reuse existing fields and fall back to the prompts below.

What always moves on is the learning. Code moves on only where it is what you would write now, knowing the answer.

## Use the existing ticket or Working

Check who may hand over the exploration (settings › Roles, by default the exploration's decision owner) and what they decided. If the decision is pending, keep the draft conditional.

Once agreed, a few lines in the ticket can be the whole handover. Fill gaps only. A separate proposal, analysis or kickoff is optional unless project rules require one.

- **Intent** — What to build, why and how to recognize success.
- **Scope** — Constraints and what stays unchanged.
- **Current state** — Next action and assumptions that could change it.
- **Evidence** — Link the relevant observation and inspectable prototype version. Say what the experiment established and where its evidence ends. Implementation checks come later.
- **Decision** — Keep acceptance pending until authorized.

For example, “Two support agents found the right account in the prototype. Time saved on live cases remains unknown.” Link the observation once. If the ticket already holds the experiment, reference its section.

## Review the code before taking it over

Sketch code was written before the answer was known. Rewriting all of it wastes what is already right. Keeping all of it means rewriting later, once other code depends on it. So decide for each part, after intent and scope are settled and before building on it.

**Ask of each part: knowing what we know now, would we write it this way?** Read the code itself, compared with the commit the sketch started from. Passing tests and a good impression in the prototype don't answer this.

| Look for | Typical sign |
|---|---|
| Fit with the final intent | Built for an earlier question, names from a dropped idea, parts nobody asked for |
| Remains of earlier rounds | Unused variants, switches, debug keys, dead code |
| Structure | In the wrong module, duplicates something the product has, ignores its conventions or boundaries |
| Data and interfaces | Shapes that the known next steps would force you to change |
| Shortcuts | Fixed values, stubs, missing error handling, synthetic data, skipped permission checks |
| What the sketch never faced | Real amounts of data, existing features, concurrent use, earlier saved data |
| Dependencies and assets | Added for speed, unclear license, no longer needed |
| Evidence | Rules without tests, tests that only repeat what the code does |

Give each part one verdict, and show the list to the owner:

| Verdict | When | What happens |
|---|---|---|
| **Keep** | You would write it the same way | Take it over, add missing tests |
| **Rework** | The approach is right, the details aren't | Take it over and fix the named points in the same change |
| **Rewrite** | You would choose another approach | Write it new. Use the sketch as an example of the behavior. |
| **Drop** | Not part of the final intent | Leave it behind |

- **Give a reason for each,** for example: "Rewrite storage lookup: it scans every item, and the real map has a hundred times more."
- **When unsure, ask what depends on it.** Be strict with data shapes, interfaces and module boundaries, where a later rewrite costs most. Be relaxed with parts that are easy to replace.
- **Match the maturity** (settings › Building). An early project can accept a known limit that is written down. A structure you already know is wrong isn't such a limit.
- **The author of the sketch is a poor judge of it.** For larger takeovers, offer a fresh session with the final intent, the diff and this table, if it is cleared for the code.

**Moving it.** From a sketch branch, start a new branch at the current main branch and bring over only what is kept or reworked. If nearly everything is kept, continuing on the sketch branch is fine once the rest is removed and main is merged in. From a folder or copy, move the parts to where the product would have them. Either way the result is a normal change: the same scope check, review and acceptance as new code.

**Size.** A large result becomes several changes. Make each as small as possible, but large enough that its owner can judge it. Propose the split.

## Close the exploration

- **Link the result** from Decision in the shared Sketchbook if separate. Keep changing implementation status in the ticket or Working.
- **Keep the sketch findable, then remove it.** Note its last commit in the Sketchbook. Delete the branch or folder once the takeover is done and only when authorized. If it was never merged, a tag keeps the commit reachable.
- **Switch the shared prototype off** when the exploration closes. Give Proof a cleared snapshot, source revision or retained recording it can inspect without the live prototype.
- **Handle recordings and data** per the retention rule agreed when others were involved.
