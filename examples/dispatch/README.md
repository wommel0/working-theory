# Two changes to how a small team hands over work

Three developers maintain an internal dispatch tool. When a shift changed mid-fix, the next developer saw green CI and assumed the fix was ready. The author still had the last edit on a laptop. This fictional team tried two practices for a fortnight.

1. **Leave a pickup note in the existing PR.** Before handing over, name the shared revision, any local work, the next action and its owner.
2. **Match evidence to the candidate.** At acceptance, open the linked run and check which revision it covered. Revisit affected checks after edits.

The team kept its existing access rules, required CI, peer approval and deployment process. It added no skills, new files, risk grades or extra meetings.

## What the next shift saw in PR 32

> **Intent** — A printed parcel label for `007` must scan as `007`.
>
> **Scope** — Dispatch agreed to change label formatting only. Invoice numbers must stay unchanged.
>
> **Current state** — Commit `c30a` is shared. Jo's font correction is still local. Jo will push it before Lee prints the next sample.
>
> **Evidence** — CI 18 passed on `c30a`. The printed barcode scanned as `7`. The correction still needs CI and a scanner check.
>
> **Decision** — Hold for Lee's review. Dispatch owns acceptance.

## How it closed

Jo pushed `c31b`. Lee checked the diff, confirmed CI 19 passed on that commit, scanned `007` on both printers and verified the invoice fixture was unchanged. Lee approved the PR. The dispatch lead accepted `c31b`. The release lead authorized deployment 44 of that build. On-call could pause printing and restore build 43 if scan errors rose.

At the next shift change, the team asked a colleague to find the tested version and the next action without opening a private chat. The PR already displayed the build ID beside the check, so they kept the link and stopped copying the ID into the note.
