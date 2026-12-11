# PocketCraft Project State

## Project
PocketCraftServer — Android Kotlin app for managing a Minecraft Java Fabric server.

## Active development stream
**Reliable Mod Downloader + Safe Minecraft Version Manager**

Priority order:
1. Fix dependency-based mod installation failures.
2. Reuse the repaired dependency engine for safe Minecraft server updates.

## Active branch
`feature/reliable-mod-downloader-and-version-manager`

## Baseline
- `main` at `e8f26bb2d95ca878c6c4798db4a4475788586d72` (observed v0.8.48).
- Prior dependency fixes exist in v0.8.44, v0.8.45 and v0.8.46; see `SESSION_STATE.md`.
- Do not assume these fixes cover all dependency graphs or transfer failures.

## Source-of-truth documents
- `docs/MOD_DOWNLOADER_ROADMAP.md`: gated implementation plan and safety rules.
- `SESSION_STATE.md`: current checkpoint, evidence and next action.
- `PROJECT_STATE.md`: persistent project-level status.

## Architecture principles
- Resolve dependency graphs before downloading.
- Preserve exact parent release selection.
- Give every dependency an explicit, visible version decision.
- Verify downloads before staging and stage all files before committing.
- Install all selected mods atomically; roll back on any failure.
- Preserve unrelated mods and configs.
- Reuse the dependency engine for Minecraft version updates.
- Keep world backup and rollback mandatory for server version changes.

## Current status
Planning and checkpoint files created. Implementation has not started. Plan 0 audit/reproduction is next.
