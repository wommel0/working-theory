# Working Theory skills

Use [five prompts](theory/proof/templates/working.md) in an existing ticket or PR, or add an agent for help. Start with one task. [Daily skills](#add-only-the-skills-you-use) and [project analysis](#the-analysis) are optional.

## Try one change

From the target project root, choose one setup.

On any agent with file access, you can ask it to follow the [trial skill](skills/try/SKILL.md) directly. For automatic discovery on another Agent Skills client, use the [custom installer target](#add-only-the-skills-you-use).

**Claude Code** loads the plugin directly from this checkout, for this session only. Pass the flag again in each new session, or [install the plugin](#loading-the-claude-code-plugin).

```bash
claude --plugin-dir /path/to/working-theory/skills
```

**Codex** can start with the chat trial alone. This command creates `.agents/skills/theory-try/SKILL.md`. Start a new session after installing.

```bash
python3 /path/to/working-theory/skills/install.py codex
```

Try the same request with `/theory:try` in Claude Code or `$theory-try` in Codex.

> I'm handing off a CSV export fix. CI passed on the PR, but my fix to preserve leading zeros is still local. Draft a short note.

The [trial](skills/try/SKILL.md) uses only what you share in chat. The note should say that colleagues cannot pick up the fix yet and CI covered an earlier version. See [a five-line example](templates/docs/README.md#how-short-can-it-be).

## Onboard an existing project

The Claude Code plugin includes all four standalone skills: try, assist, init and resume. For Codex, add the other three from the project root or select just the ones you need. Start a new session after installing.

```bash
python3 /path/to/working-theory/skills/install.py codex theory-assist theory-init theory-resume
```

| Task | Claude Code plugin | Codex | Result |
|---|---|---|---|
| Work from supplied text | `/theory:try` | `$theory-try` | Chat only |
| Trace behavior or draft a handover | `/theory:assist` | `$theory-assist` | Answer from authorized local sources |
| Pick up a change | `/theory:resume` | `$theory-resume` | Status, or action when requested |
| Preview a guide | `/theory:init preview` | `$theory-init preview` | Draft in chat |
| Save the guide | `/theory:init write` | `$theory-init write` | Guide and a link from an existing docs index when in scope |
| Check for drift | `/theory:init refresh` | `$theory-init refresh` | Proposed diff, applied only on request |

For local Claude Code copies, replace `codex` with `claude` in the installer command. Use `/theory-assist`, `/theory-init` and `/theory-resume` for those copies. Installing these skills leaves project documents and settings alone.

[Assist](skills/assist/SKILL.md) and [init](skills/init/SKILL.md) inspect only authorized local sources. Name any custom settings and restricted areas. Neither runs tests or contacts remote services.

### One solution with many components

Start with one outcome. Name each checkout the agent may inspect and make it available in the agent’s workspace. From a `booking` repository, for example, try the following. The examples use Codex names. In Claude Code use `/theory:init` and `/theory:assist`.

```text
$theory-init preview How does booking a pickup lead to a driver assignment? Read this checkout and ../routing. Show the smallest useful test and where to look next.
```

If booking sends a v2 event and routing expects v1, look for a translation. If the guide calls a dependency missing, check the authorized paths. For a narrower question, use assist.

```text
$theory-assist Read only this booking checkout and ../routing. If booking retries a request, what does routing return by default? What does booking show the user? Which test would catch a second assignment?
```

Keep one guide in the agreed repository. Expand it as new questions arise.

```text
$theory-init write Save that guide here. Link it from our docs index. Leave routing untouched.
$theory-init refresh Revisit the event mismatch. You can read this checkout, ../routing and the broker bindings in ../fleet-deploy/staging. Propose a focused update.
```

### What the project gains

Init reuses an existing overview or proposes `docs/working-theory/project.md`. The [template](skills/init/project-template.md) covers purpose and state, system map, working agreements, verification and operation, and decisions and handover. Use the project's language. Link to maintained sources and flag what could not be verified. Keep live status in the ticket or change record.

[Give a fresh reader one changed input](theory/proof/02-context-window.md#getting-oriented-in-a-large-solution). Can they predict the outcome from the guide alone? Include the deciding rule, a small example and what the nearest test actually asserts. See the [shipping hub guide](../examples/shipping-hub/project.md).

### Pick up a change

[Resume](skills/resume/SKILL.md) looks for the work by topic or ID, checks what the local version contains and flags anything another checkout would lack. Use `/theory:resume` with the Claude Code plugin, or install `theory-resume` for Codex as [above](#onboard-an-existing-project).

```text
$theory-resume Where did we leave the export fix? What still needs checking?
$theory-resume Continue the CSV fix. Run the local tests and draft the ticket update in chat.
```

The first request stays read-only. The second asks for action within existing permissions. Acceptance and deployment still need the appropriate authority.

## Make it yours

State [personal preferences](theory/shared.md#personal-preferences) in chat or private instructions. For example, “I know the backend. Start with a failing case. For frontend work, explain the trade-offs and challenge my first idea.” [Project settings](templates/theory-settings.md#shared-expectations) hold shared requirements and controls. Personal instructions cannot grant access or skip a required check.

## Add only the skills you use

Choose from [12 daily skills](templates/README.md#which-template-for-which-step) and their [document templates](templates/docs/README.md). Run the [installer](install.py) with Python 3 from the target project root. It uses the standard library, installs the defaults and refuses a folder without `.git` unless you pass `--force`. After an [analysis](#the-analysis), the adopt skill can fill the settings from the team's decisions.

```bash
# Preview a handover skill. Omit --dry-run to install.
python3 /path/to/working-theory/skills/install.py codex proof-working --dry-run

# Install two exploration skills for Claude Code.
python3 /path/to/working-theory/skills/install.py claude sketch-frame sketch-handover

# Install a skill into a project-local directory recognized by another agent.
python3 /path/to/working-theory/skills/install.py custom --skills-dir path/to/skills proof-working
```

The installer copies selected skills and dependencies to `.agents/skills/` for Codex, `.claude/skills/` for Claude Code, or the project-relative directory you supply for `custom`. Use the directory your client recognizes, or point the agent to the installed `SKILL.md` directly. With no names the installer copies only `theory-try`. Daily skills also get settings and relevant templates under `docs/working-theory/`.

It keeps identical files and existing settings marked `theory-settings: v1`. A conflicting copy stops installation before any writes. Reconcile the differences before retrying, preserving [shared expectations](templates/theory-settings.md#shared-expectations) and decided permissions.

For a first use, fill the applicable shared requirements, cleared sources, owners and record location in `docs/working-theory/theory-settings.md`. Empty clearance limits the daily and standalone skills to cleared summaries. Add optional settings as the work calls for them and enforce access in the tools. Try `$proof-working summary` in Codex or `/sketch-frame Would a sample invoice help someone spot a duplicate?` in Claude Code.

## The analysis

Use the start skill to scope one recent change and a question about how work went. Trace that change with walkthrough, explore undocumented decisions with interview, assess reviewer context or establish a baseline. Use scan for specific gaps or a requested inventory. Propose a small trial once the evidence is sufficient. The Claude Code plugin includes all eight analysis skills. With a local install, select the analysis skills you need and use their installed names.

```bash
python3 /path/to/working-theory/skills/install.py codex theory-start theory-walkthrough theory-interview
```

The installer includes the references and templates each analysis skill uses. To use the skills directly from this checkout, keep the directory layout and ask your agent to read the relevant `skills/skills/<name>/SKILL.md`.

| Installed name | Claude Code plugin | Purpose |
|---|---|---|
| `theory-start` | `/theory:start` | Create or resume the analysis, record scope and read consent |
| `theory-scan` | `/theory:scan` | Inventory components, delivery, tests, documentation and controls |
| `theory-walkthrough` | `/theory:walkthrough` | Trace a recent change and find where someone had to guess |
| `theory-interview` | `/theory:interview` | Ask stakeholders about gaps in the available evidence |
| `theory-context-window` | `/theory:context-window` | Compare what reviewers can discover with what the change affects |
| `theory-baseline` | `/theory:baseline` | [Interpret supplied figures in chat](skills/baseline/SKILL.md#advice-in-chat) without setup, or establish a baseline from reports or a sample of recent changes |
| `theory-proposal` | `/theory:proposal` | Propose first steps and record decisions and open questions |
| `theory-adopt` | `/theory:adopt` | Install selected templates and apply confirmed project settings |

### Loading the Claude Code plugin

Use the [live checkout](#try-one-change) or run `/plugin marketplace add /path/to/working-theory` followed by `/plugin install theory@working-theory`. For analysis, use Git and optionally `gh` or `glab` for platform data.

### What the analysis reads and writes

The [status file and outputs](reference/conventions.md#the-analysis-folder) default to `docs/working-theory/`. Supply the exact path for a custom folder. The project guide from init grants no read consent; the analysis records its own consent in the status file.

- Start records allowed sources and paths, the approved AI tool and workspace, and who can read the saved analysis. Each step checks those decisions against current policy. Levels range from user descriptions through local files and history to read-only GitHub or GitLab access. Ticket data comes from cleared exports.
- Findings distinguish observations, reports and inferences. Review the [evidence sources](reference/evidence-sources.md) and gaps before relying on recommendations. Pull request times can only approximate the time from agreed intent to acceptance.
- The [analysis rules](reference/conventions.md#safety-and-data) cover anonymization, secrets and temporary exports. Only adopt can change files outside the analysis folder, with confirmation for each destination. The team owns decisions.

## Maintaining

- Check the [plugin manifest](.claude-plugin/plugin.json) for the version. Update it and the [marketplace](../.claude-plugin/marketplace.json) together for a release. When changing a template, update its version and the relevant [skill](templates/README.md) or [document](templates/docs/README.md) catalog.
- Edit `theory/` at the repository root. Run `make bundle` to refresh the [distributed copy](theory/BUNDLE.md) and the generated Working and Sketchbook templates. Only `BUNDLE.md` carries the bundle hash, which the analysis records. `make check` verifies skill-relative citations such as `../../theory/proof/README.md` › "Roles". Check shorter citations by hand when headings or bold labels change.
- From the repository root run `make check` with PyYAML available to the system Python (`python3 -I` ignores user site-packages). It verifies generated copies, relative links, images and anchors, the skill catalog, installer dependencies, template versions against their catalogs, skill resources and cited sections, the plugin version and license, the permission manifest and the example records. Use `claude plugin validate skills` and `claude plugin validate .` for the plugin and marketplace.
