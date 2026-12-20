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
