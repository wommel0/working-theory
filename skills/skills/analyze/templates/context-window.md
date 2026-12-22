# Context Window: <project>

<YYYY-MM-DD> · concept bundle `<version and hash>` · inputs: <scan, walkthroughs (ids), interview sessions>

## Summary

- **Available today:** level <0–3> (<component groups, if they differ>)
- **Typical changes need:** level <0–3>, because <reach seen in the walkthroughs and scan>
- **Gap and its effect:** <what AI review can't see today, so humans must cover it>
- **First improvement:** <one line>

## The seven information items

| # | Information | Where it lives here | Discoverable by an agent | Current / owner | Access limits | Label, evidence |
|---|---|---|---|---|---|---|
| 1 | The change and its Working | | | | | |
| 2 | Full current source of the changed component | | | | | |
| 3 | Solution architecture picture, with deliberate decisions | | | | | |
| 4 | Current source of related components | | | | | |
| 5 | Related changes | | | | | |
| 6 | Deployment and configuration | | | | | |
| 7 | A running environment | | | | | |

Discoverable: yes · with pointer · no.

## Architecture picture

| Criterion | State here | Evidence |
|---|---|---|
| Links to components, sources and owners | | |
| Connections, builds and tests | | |
| Map owner and last check | | |
| External limits, owners and verification | | |
| Gaps from reviews feed back | | |

## Levels

| Component group | Level available | Level typical changes need | Basis |
|---|---|---|---|

Floor rule applied: <where only level 0–1 is available, interface, shared-data and configuration changes are treated as cross-component>

## Practical improvements

| # | Improvement | Expected level | Effort | Suggested owner (role) | Why it's needed (evidence) |
|---|---|---|---|---|---|

## Human review until the gap closes

- <change type or area> → <what a human must check, and who>

## Sample context statement

For <walkthrough id>, as an AI review could have written it here today:

```markdown
Context: level <n>
Considered: <components @ version, architecture points, decisions>
Related changes: <PRs in other components, recent records in the area>
Not available: <…>
Cross-component conclusions: <…>
```

## Not seen

- <what wasn't accessible>

## Changes

- <YYYY-MM-DD> · first version
