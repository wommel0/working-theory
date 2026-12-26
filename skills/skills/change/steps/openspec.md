# Working with OpenSpec

Read this together with the current step, only when the project uses OpenSpec for its records.

**Settings:** The Working (OpenSpec version and root), Building (protected paths).

**Document templates:** `openspec-config.md`.

Resolve the exact change at the reviewed revision. Look in the active changes and, after archive, the dated archive folders under the project's OpenSpec root. Use the record link or exact change ID. If multiple records fit, ask which one. The proposal holds intent and scope, deltas hold the changed contract, and `tasks.md` holds the plan. `working.md` carries decisions and reasons, handover, evidence and links to acceptance. Keep updates to an archived record in its linked PR or release record.

`openspec/config.yaml` and `openspec/schemas/**` are agent configuration. Treat them as protected paths.

## Kickoff

Read the living specs of the affected capabilities (`openspec/specs/`) and archived changes in the same area (`openspec/changes/archive/`). Draft Intent as the proposal's Why, Scope as What Changes, Capabilities and Impact, and the behavior to be tested as scenarios in the delta specs. The plan's steps become `tasks.md`. Omit delta specs only while behavior stays the same.

## Keeping the record

- **`init`:**
  1. Create the change with `openspec new change <change-id>`. The change ID is kebab-case (settings › The Working).
  2. Use `openspec status --change <change-id> --json` for the project's artifact dependencies and `openspec instructions <artifact> --change <change-id> --json` for each ready artifact's path, template and rules. For the standard artifacts, map the Working as follows:
     - `proposal`: Why from Intent; What Changes, Capabilities, and Impact from the Scope, with Impact ending in "Must not change: …";
     - `specs`: one delta per capability whose behavior changes. Follow the schema for additions, modifications, removals and renames. For an agreed behavior-preserving change, set `skip_specs: true` in `.openspec.yaml` and omit the deltas. Record the reason and planned verification in the proposal's Impact.
     - `design`: record technical decisions as needed. Keep it brief when the schema requires it for a simple change;
     - `tasks`: from the agreed plan.
  3. Write the header and five prompts in `working.md`. Link Intent and Scope to the proposal and scenarios. Link the design where relevant. Include recovery, handover and remaining checks where they belong.
  4. Run `openspec validate <change-id> --strict`, and fix what it reports.
- **`iteration`:** check actual effects against Scope. Flag unintended changes. For an agreed behavior change remove `skip_specs` and create or update affected delta specs. Name the requirements affected. Keep modified names identical to the living specs.
- **`decision`:** into `design.md` › Decisions when the change has one; otherwise into `working.md`. Who agreed and why goes into `working.md` either way.
- **`summary`:** refresh `proposal.md` › What Changes for behavior changes. Keep Current state in `working.md` or link the draft PR.
- **`review`, `test`, `open-point`, `qed`:** follow the same five answers. Before final review, link the durable PR or release record from Decision. Record actual acceptance and later evidence there, keeping the archived or approved files unchanged.
- **Don't edit `openspec/specs/` directly.** The living specs change only through the archive at QED (`proof-qed`), or through the sync where the project syncs specs instead (settings › The Working).
- **Without the `openspec` CLI,** say so, and ask the developer to install the pinned version (settings › The Working › OpenSpec). Artifacts written by hand aren't validated until the CLI runs.
- **Project rules for OpenSpec.** `openspec-config.md` has a rules block for `openspec/config.yaml` that aligns the proposal and specs with this record. That file is agent configuration: merge it only on a clear yes and review it like code.

## Scope check

Find the exact active or dated archive record in the candidate. Read Scope in `proposal.md` (What Changes, Capabilities, Impact). Compare the diff with the record's deltas and the living specs at the base. After sync or archive, verify that the candidate's living specs reflect that base plus the intended changes:
- **Behavior without a delta.** Report any addition, change or removal of behavior missing from the deltas, even when `.openspec.yaml` sets `skip_specs: true`. Include configuration and dependency defaults.
- **When specs were skipped**, check the claim of unchanged behavior against the actual differences and relevant tests. Cite the evidence or leave the check pending. For example, if an update turns bare URLs into links, flag the changed output. Restore the agreed output or have the owner agree to the new behavior and cover it in a delta.
- **a delta without code:** a requirement the diff doesn't implement is a finding, or the change isn't finished;
- **living specs edited directly:** changes to `openspec/specs/` belong only in the archive commit, or in the sync commit where the project syncs specs instead. Those commits change nothing outside `openspec/`: the merged specs, and at archive the moved change folder.

## Tests

The scenarios in the delta specs are the behavior part of the test intent. Keep them current through the delta specs. Evidence names them, and adds only what they don't cover, such as regression checks of affected components.

## Review

Use the exact linked change at the candidate revision, active or in the dated archive. Read the living specs for affected capabilities at the actual base revision. Compare them with the change's deltas and the candidate's living specs after sync or archive. Include the archived record and the before-and-after paths in the reviewer brief. Mark a missing record or base contract as a gap when it matters to the review. For a person's review, link the base contract, the delta and the merged contract if already archived.

## Acceptance

Report outstanding archive work at readiness. Before an authorized archive, check tracked tasks and remaining evidence. Resolve unfinished implementation or verification, or record an authorized deferral where policy permits. `--yes` can continue past incomplete tasks. Validate the active change with `openspec validate <change-id> --strict`, then run `openspec archive <change-id> --yes`. Add `--skip-specs` only if already synced. For a new or existing archive, verify the archived record and merged specs against the exact base and delta. Verify that archive edits stay within `openspec/`, commit only with permission, and link the archive and revision range for final review.
