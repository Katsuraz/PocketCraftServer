# GitHub Spec Kit workflow for PocketCraft

PocketCraft adopts the official GitHub Spec Kit as its requirements and delivery workflow.

- Upstream: https://github.com/github/spec-kit
- Constitution: `.specify/memory/constitution.md`
- Product roadmap: [EXPANSION_ROADMAP.md](EXPANSION_ROADMAP.md)

## Initialization

Use the current installation instructions and supported Specify CLI command from the official Spec Kit repository. Initialize Spec Kit in this existing repository (do not overwrite PocketCraft files), then commit the generated official templates, scripts, and configuration under the upstream-prescribed `.specify/` layout.

Do not copy templates from an old tutorial or invent CLI flags. Check the current upstream README and release notes at initialization time.

## Required feature workflow

1. **Constitution:** maintain the product rules in `.specify/memory/constitution.md`.
2. **Specify:** define user stories, scope, functional requirements, non-functional requirements, edge cases, and measurable acceptance criteria.
3. **Plan:** document architecture, Android lifecycle, storage/data migration, networking, security, compatibility, dependencies, and observability.
4. **Tasks:** produce dependency-ordered implementation tasks, each with test expectations.
5. **Analyze:** check the spec, plan, and tasks for missing requirements, conflicting assumptions, security issues, and untestable acceptance criteria.
6. **Implement:** begin only after the agreed full feature scope has been specified and integrated. Follow the project's no-incremental-build/testing constraint.
7. **Verify:** complete consolidated CI, device, world-data, and external-network validation before release.

## Initial specification set

Create separate but cross-linked specifications for:
- World backup, chunk inspection, protected areas, and selective regeneration.
- Anvil-MC feature parity inventory and PocketCraft improvements.
- Mod/plugin/datapack/modpack lifecycle and compatibility-aware updates.
- Server lifecycle, monitoring, console, player/file/world management, and automation.
- Playit-first guided hosting, tunnel lifecycle, Geyser/NetherNet, and player join/invites.
- Signed app updates, migration, recovery, security, and consolidated validation.

Do not claim Spec Kit is fully initialized until its official CLI-generated project files and templates have been committed.


## Current official Spec Kit guidance (reviewed 2026-12-21)

Official documentation:
- Repository: https://github.com/github/spec-kit
- Installation: https://github.github.io/spec-kit/installation.html
- Spec-driven development quickstart: https://github.github.io/spec-kit/

Spec Kit now supports multiple process types and reusable integrations, extensions, presets and workflows. PocketCraft will use its Spec-Driven Development (SDD) process for feature work, while bug-fixing or idea-assessment processes can be considered later if needed.

### Initialize in this existing repository

The repository already contains PocketCraft code and a manually-authored .specify/memory/constitution.md. It is **not yet a complete official Spec Kit installation**. Before initializing:
1. Commit and back up the current repository state.
2. Choose the actual coding-agent integration used by the project; do not assume Copilot.
3. Install the official Specify CLI from PyPI or a pinned official Spec Kit release. For reproducibility, prefer a pinned release tag when selecting the source-install route.
4. Review the official existing-project guide and merge behavior.
5. Initialize the existing repository with the documented --here --force --non-interactive --integration <integration> flow, only after confirming it will preserve existing files.
6. Run specify version; periodically run specify self check.
7. Reconcile the manually drafted constitution with the generated official structure and commit generated templates, scripts and integration files.

Official docs currently list Python 3.11+, uv or pipx (or pip), a supported coding agent, and PowerShell 7+ for Windows PowerShell scripts. Python scripts can be selected if PowerShell 7 is unavailable.

### SDD command sequence

For each major feature or cross-cutting capability:
1. /speckit-constitution — update principles only when project-wide rules change.
2. /speckit-specify — create the user-facing specification and measurable requirements.
3. /speckit-clarify — resolve ambiguities before architecture is locked.
4. /speckit-plan — define implementation architecture and constraints.
5. /speckit-tasks — create dependency-ordered implementation tasks.
6. /speckit-analyze — inspect consistency and missing requirements across artifacts.
7. /speckit-checklist — create requirement-specific quality gates.
8. /speckit-implement — implementation after the planning gate is lifted.
9. /speckit-converge — compare implementation with artifacts and record remaining work; repeat until converged.

Commands are invoked in the selected agent's chat using that integration's syntax, not blindly pasted into a terminal. Review each generated artifact before proceeding.

### PocketCraft planning gate

The user has explicitly requested that app builds and repeated device testing be deferred until planned features are integrated. Spec Kit can still be initialized and used to create/review specs, plans, task maps and consistency analyses during this phase. Do not invoke implementation or create APK releases until the full agreed scope is specified and the user lifts the planning gate.
