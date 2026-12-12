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
Planning files and initial source audit completed. Implementation checkpoints include bounded verified download retries, staging before live-folder commit, Fabric mod-ID collision checks, and candidate-scoped rollback when a release candidate fails. PR #35: https://github.com/Katsuraz/PocketCraftServer/pull/35 (draft, unmerged). Commit `1ec981a9fa8bfe30131f13a33461c2f0acf70cb1` contains candidate rollback; `db3c6a3ebc6a75ad3c84ee25f57b65e2df523bc4` updates this state file. CI run `48917981178` passed Android build and emulator UI tests on the preceding source commit `621e9258064261a194ce04f76bb0e31b1713a532`; the later rollback change has not yet been validated by that run. Remaining risks: no deterministic resolver/transaction tests yet; no real dependency-bearing mod reproduction on device; downloader cannot be called fixed until these gates pass. Next: add focused tests for candidate rollback, nested/shared/cyclic dependencies, and commit rollback; then obtain CI evidence on the exact current head and perform a real-device integration install.
