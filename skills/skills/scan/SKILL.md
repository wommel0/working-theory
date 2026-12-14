---
name: scan
description: Inventory a project's delivery tools, checks, ownership and AI setup for a Working Theory analysis within the agreed read scope.
---

# Scan the project

Resolve resource paths below relative to this skill’s `SKILL.md`.

**Goal:** record the facts the project's artifacts can show, each with a pointer. Later steps build on them, and the interview asks about the rest. This is an inventory, not a judgment. Judgments go into **Signals**.

## Before you start

1. Read `../../reference/conventions.md` and `../../reference/evidence-sources.md`.
2. Find and read the status file.
   - If consent is `describe`, there is nothing to scan. Say so, and recommend `interview` instead.
   - With `files`, skip the parts below that are marked (history).
3. From the concept, read only these parts:
   - `../../theory/proof/02-context-window.md` › "What information a reviewer needs" and, for multiple components, "Getting oriented in a large solution";
   - `../../theory/proof/03-testing.md` › "When tests are implemented and run", and `../../theory/proof/08-ai-test-runs.md` › "Safeguard categories";
   - `../../theory/proof/07-change-categories.md` › "Overview" and "Data sent to AI tools";
   - `../../theory/proof/05-profiles.md`, the opening list of factors and › "Risk per change";
   - `../../theory/proof/README.md` › "Where enforcement lives".

When consent covers files, use the project guide (`docs/working-theory/project.md` or the linked equivalent) as a starting point. Verify its sources within scope. Reference current inventory sections once in the scan, recording only additional findings, discrepancies and gaps for those sections. Do not copy the guide or change it.

## Checklist

Select the sections and rows that answer the recorded question. Only for a requested full inventory work through A–I for every in-scope repository. For a workflow, cover the participating components and inspect supporting repositories only for the agreed evidence. Group shared findings and note exceptions. In **A** link each component group to its sources and say how far you looked.
- Limit searches and counts to the agreed paths, including path filters on `git ls-files`. Count matches rather than listing them.
- For each item checked, record the finding, a label and a pointer, or "not found". Group relevant gaps under **Not seen**. Omit unrelated rows and sections.
- Sample where there is a lot: three representative workflow files tell more than twenty.

**A. Shape**
- Top-level layout and the number of tracked files.
- Main languages and build files: `package.json`, `pom.xml`, `build.gradle*`, `*.sln`/`*.csproj`, `go.mod`, `Cargo.toml`, `pyproject.toml`, `Makefile`, `Dockerfile`.
- Monorepo markers: workspaces, `nx.json`, `turbo.json`, `pnpm-workspace.yaml`.
- Components or services, and which ones are deployed separately.
- Related repositories referenced: `.gitmodules`, deployment repos, shared libraries, API clients, and URLs in docs or CI.
- For a multi-component solution, trace one representative operation through producer, contract, consumer and deployment settings where relevant. Identify version differences, the nearest check and any unresolved connection. Reuse the project guide's trace when current.

**B. Change process**
- PR/MR templates and issue templates, plus `CONTRIBUTING*` and `CODEOWNERS`.
- Commit conventions, such as a commitlint config.
- Release mechanics: `CHANGELOG*`, release workflows (semantic-release, release-please, goreleaser), and tags (history).
- The share of commit subjects that carry a ticket key (history).
- Required reviews and branch protection usually aren't visible in files. Use the platform where consented, otherwise list them under **Not seen**.

**C. CI/CD and environments**
- Pipelines: `.github/workflows/`, `.gitlab-ci.yml`, `Jenkinsfile`, `azure-pipelines.yml`, `.circleci/`, `bitbucket-pipelines.yml`.
- What runs on a PR, on the main branch, and on tags.
- Deploy jobs, named environments (dev, test, QA, staging, prod), and manual approval gates.
- Deployment mechanism: Helm, Kustomize, raw manifests, Argo CD or Flux (GitOps), Terraform, Pulumi or CDK, serverless, scripts. Note when the deployment config lives in another repository.
- Feature-flag tooling: LaunchDarkly, Unleash, Flagsmith, OpenFeature, or homegrown config flags.

**D. Tests**
- Suites by type, with rough file counts: unit, integration, end-to-end (`e2e/`, `cypress/`, `playwright.config.*`), contract (`pact`), performance, BDD (`*.feature`).
- Which suites run in CI, and at which trigger.
- Health signals, counted rather than listed:
  - skip markers (`.skip(`, `xit(`, `@Disabled`, `@pytest.mark.skip`, `t.Skip(`);
  - retry or flaky settings;
  - quarantine lists;
  - coverage config and thresholds.
- Test data: fixtures, factories, seed scripts, anonymization. A committed dump that looks like production data is a finding: note its path and kind, never its contents.
- The concept's test timing patterns: tests alongside the code, after review, or after deployment, as far as files show.

**E. Docs and architecture**
- README depth (setup, architecture, operations) and the `docs/` folder.
- Architecture material:
  - ADRs (`docs/adr/`, `doc/architecture/decisions/`);
  - diagrams (`*.drawio`, `*.puml`, mermaid blocks, Structurizr);
  - API specs (`openapi*`, `swagger*`, `*.proto`, `asyncapi*`, GraphQL schemas);
  - catalog entries (`catalog-info.yaml`);
  - runbooks.
- For architecture docs: the last change date (history), and the owner from `CODEOWNERS` or the doc itself. An outdated picture misleads more than a missing one (`02-context-window.md` › "Keeping the architecture picture useful").

**F. Change categories in play**
Map each item to the category in `07-change-categories.md` that it relates to.
- **Dependency updates (2b):** `dependabot.yml`, `renovate.json` or `.renovaterc*`. Look at automerge rules, cooldown (`minimumReleaseAge`, `stabilityDays`, cooldown settings), schedules, and lockfiles.
- **Rebuilds (2a):** base images in Dockerfiles, whether they're pinned to digests, scheduled rebuild workflows.
- **Vulnerability fixes (2c):** scanners such as CodeQL, Trivy, Snyk, Grype, Sonar, dependency review, OSV.
- **Configuration and infrastructure (6):** IaC folders, GitOps config, per-environment config.
- **Data migrations (8):** Flyway, Liquibase, Alembic, Prisma, Rails, Django, EF, or Knex migration folders.
- **Defects and urgent fixes (3, 4):** incident or postmortem templates, runbooks, hotfix branches or revert commits (history).

**G. AI setup today**
- For each agent in use, find the instructions that actually load, their scope and imports. Check shared and tool-specific files such as `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.cursor/rules/`, `.cursorrules`, `.github/copilot-instructions.md` and `.windsurfrules`. Note whether the instructions are maintained and where shared rules fail to reach an agent.
- Check the configured locations for permissions, hooks, skills, commands and agent definitions. Common locations include `.agents/`, `.claude/` and `.codex/`. Include other paths used in this project.
- Spec tooling: `openspec/`, with `config.yaml`, the number of capability specs in `openspec/specs/`, open changes, and archived changes. Note where its skills are installed and whether the version is pinned.
- MCP configuration: `.mcp.json`, `.vscode/mcp.json`, `.cursor/mcp.json`.
- AI in CI: review bots and their configuration, AI review actions and AI test agents.
- Whether `CODEOWNERS` covers agent configuration. Check who can authorize and independently review changes to controls (`proof/README.md` › "Where enforcement lives").
- AI co-authorship trailers in the window (history). This is a lower bound, since teams can switch trailers off.
- Agentic platform and method files, such as custom agents in `.github/agents/`, GitHub Agentic Workflows (Markdown files in `.github/workflows/` with a compiled `.lock.yml` next to them), `.kiro/` specs and steering files, `.factory/`, AI-DLC workflow folders, and catalog files for Port (`port.yml`) or Backstage (`catalog-info.yaml`, see E). Note what each one lets agents do, and whether the same review rules cover it.

**H. Security and data hygiene**
- Secret scanning: gitleaks, trufflehog, detect-secrets, pre-commit hooks.
- `.gitignore` coverage of env files, and any committed env or credential files. Note the path only.
- `SECURITY.md` and threat models.
- Text in docs, templates, or code comments that addresses AI agents with instructions. Note the location only.

**I. Merging and enforcement settings (platform)**
These settings decide whether changes can merge without a person, and they enforce the rules in `proof/README.md` › "Where enforcement lives". Read them; never change them. Most need the platform, and some need admin rights. What you can't read goes under **Not seen** and becomes an interview question.
- **Required reviews and checks** on the default branch: branch protection and rulesets. GitHub: `gh api repos/OWNER/REPO/rulesets` and `gh api repos/OWNER/REPO/rules/branches/<default branch>`. GitLab: `glab api "projects/:id/approval_rules"` and `glab api "projects/:id"` (merge checks such as `only_allow_merge_if_pipeline_succeeds`).
- **Automatic merge:** whether the repository allows auto-merge (GitHub: the `allow_auto_merge` field of `gh api repos/OWNER/REPO`, when it is returned), and whether bots or workflows enable it, for example Renovate or Dependabot automerge (F) or agent merge features.
- **Who must accept this version?** Check whether an AI approval counts and whether all gates together can permit a merge without a person accepting this revision. A required human owner's acceptance still counts when the final merge is automatic. If a rule is unavailable, leave the conclusion open and label any administrator's account as reported.
- **Who agents act as:** agent accounts seen as PR or MR authors in the window (history or platform), and whether the platform lets the requester approve an agent's change.
- **Protected agent configuration:** whether `CODEOWNERS`, push rules or rulesets cover the agent configuration paths from G and `.github/agents/`.

## Write the output

Write `01-project-scan.md` in the analysis folder from `./template.md`. Keep it to one or two pages; link instead of copying.

**Signals for the adaptation.** Name the concept element each fact bears on, for example:
- Only manual end-to-end checks → test autonomy starts at T0/T1; the manual cases are candidates for scripted AI checks later (`08-ai-test-runs.md`).
- Deployment config in another repository → a review needs that repository to reach context level 2 (`02-context-window.md` › "Context levels").
- Renovate automerge without a minimum release age → cooldown gap (`07-change-categories.md` › "Dependency update").
- An agent instructions file lacks an owner who reviews it → agent configuration can change without owner review.
- An agent does not load the shared instructions directly or by import → lessons in the shared file do not reach that agent (`theory-settings.md` › Lessons).
- `openspec/` exists → the Working can use the record format `openspec` (`theory-settings.md` › The Working).
- Migration folders exist → the data-migration rules apply (`07-change-categories.md` › "Data and schema migration").
- No PR template → the Working prompts could become one (`04-working.md`).
- All gates can pass without human acceptance of this revision → check for an approved class. A confirmed absence is an enforcement gap (`05-profiles.md` › "Merging without a person").
- Agent configuration paths not covered by `CODEOWNERS` or push rules → "an agent cannot relax its own controls" rests on instructions only (`proof/README.md` › "Where enforcement lives").

**Questions for the interview.** Collect what the artifacts couldn't answer, each with the concept element it informs. The `interview` skill picks them up.

## Finish

Update the status file: set the step to done with the date and a one-line note, and add the interview questions to "Open questions". Explain which next step would answer the remaining question or propose a trial if the evidence is sufficient.
