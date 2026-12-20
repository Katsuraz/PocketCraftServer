# PocketCraft Project State

Last updated: 2026-12-21

## Current phase
Planning and specification only. Implementation, APK builds, release builds and repeated physical-device testing are intentionally deferred until all 12 planning batches are complete and the user explicitly approves moving into implementation.

## Current position
- Completed planning setup: expansion roadmap, Spec Kit workflow draft, backup/restore specification, feature-parity tracking, and 12-batch execution plan.
- Batch 10 has been expanded to include a first-class interface, navigation and interaction design workstream.
- **Next batch to execute: Batch 1 — Baseline source audit and planning foundation.**
- Batch 1 has not yet been marked complete. Its task is to inspect actual repository source and establish evidence-backed implementation status, reusable components and blockers. Do not infer implementation from README claims alone.

## Product and UX direction
PocketCraft should feel **minimalistic, calm, clear and easy to navigate**, not like a crowded server-control dashboard.

Principles:
- Task-first screens with a clear visual hierarchy and restrained decoration.
- A small, stable set of primary navigation destinations.
- Make the active server and its current state obvious on every server-specific screen.
- Keep common actions easy to reach: start/stop, Play Together, console, add-ons, backups.
- Use progressive disclosure: simple defaults and essential controls first; advanced options in clearly named sections.
- Avoid deep menu nesting, duplicate navigation paths, cluttered cards, excessive borders, heavy blur, decorative gradients and constant animation.
- Every screen should make it clear where the user is, which server is selected, and what they can safely do next.
- Preserve and refine the existing Woodland and Midnight theme identities; use one shared design system and reusable components.
- Phone-first, readable on modest/low-resolution Android devices, accessible, scalable text, screen-reader labels, reduced motion and Filipino-ready localization.
- Show important states with concise text and accessible indicators; never communicate status by color alone.

## Scope decisions and constraints
- Preserve the existing native Kotlin Android app and current user data compatibility.
- No Termux dependency.
- Phone-to-phone migration is out of scope; robust backup and restore are the chosen path.
- Add-on-only backup profiles are in scope and must exclude worlds, player data and dimensions.
- Destructive actions must use preview, explicit confirmation, safe execution, verification and rollback where possible.
- No automatic deletion, world mutation, mod replacement, restore or repair without explicit confirmation.
- Keep local administration usable offline where technically possible; provider/cloud features must state their requirements.
- Android background execution, storage, memory, thermal and battery limits must be treated as first-class constraints.

## Planning workflow
The authoritative sequence is [docs/BATCH_PLAN.md](BATCH_PLAN.md): one user message of **next** advances exactly one batch. Each batch must update its relevant specifications and this project-state file. Do not skip batches or begin implementation early.

After Batch 12:
1. Present the integrated implementation-ready plan and verification matrix.
2. Wait for explicit user approval to leave planning mode.
3. Implement in dependency order, using CI/static/unit/integration checks as appropriate.
4. Defer the consolidated physical-device validation campaign until the integrated feature set is ready, minimizing repeated installs and user testing.

## Key planning documents
- [Batch plan](BATCH_PLAN.md)
- [Expansion roadmap](EXPANSION_ROADMAP.md)
- [Backup and restore specification](BACKUP_RESTORE_SPEC.md)
- [Anvil-MC feature parity matrix](ANVIL_PARITY_MATRIX.md)
- [Spec Kit workflow](SPEC_KIT_WORKFLOW.md)
- [Spec Kit constitution](../.specify/memory/constitution.md)

## Next action
Execute Batch 1: audit the actual repository tree and source for app architecture, persistence, server lifecycle, file operations, backup/import/export, add-on management, logs, Playit/Geyser, CI and tests. Produce a source-backed gap matrix and domain glossary, then update this file with evidence and the next batch number.
