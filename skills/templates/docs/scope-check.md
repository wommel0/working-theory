<!-- Working Theory document template 0.1.0 · for proof-scope-check, proof-review, proof-human-review · from Proof v0.1.0, 01-flow.md › Review loop (scope check from the diff). Only the short form goes into the Working. -->

# Scope check: <change id>

Reviewed target: [base/head SHAs or local state] · Date: [date] · Index, unstaged changes and untracked files: [included / exclusions and reason]

## Touched components

| Component | Files | Lines (+/−) | In Scope? |
|---|---|---|---|
| | | | yes / no / affected component |

## Compared with the Scope

- Outside Scope: [files or components, or "none"] → resolved by: [added to Scope with a reason / moved to its own change / reverted]
- In Scope but untouched: [… and whether that's intended]

## Flags

| Flag | Where | Note |
|---|---|---|
| Test weakened (assertion removed or changed, skip added, test deleted) | | review item |
| Agent configuration changed | | review as code |
| Protected path changed (CI, code owners, hooks, permissions, secrets) | | requested by the developer: yes / no |
| Possible secret | [location only] | |
| Size beyond the split threshold | | propose a split |
| Generated or vendored files | | |

## Short form for the Working

```text
Scope check (<target, included/excluded local work>): touches <components> · <n> files, +<a>/−<d> lines
Outside Scope: <…, or "none"> · Untouched but in Scope: <…>
Flags: <…, or "none">
```
