# PocketCraft Session State

## Current task
Reliable dependency-aware mod downloader first; safe Minecraft server version manager second.

## Repository baseline
- Repository: https://github.com/Katsuraz/PocketCraftServer
- Baseline branch: `main`
- Baseline commit observed: `e8f26bb2d95ca878c6c4798db4a4475788586d72`
- Baseline release/version observed: PocketCraft 0.8.48
- Working branch: `feature/reliable-mod-downloader-and-version-manager`
- Branch created from `main` during this session.
- Planning checkpoint commits: roadmap `fcb9f463f1c44fbafe0dcc63316303a31d490237`; session state `c17e184b995d6681e43f18441a908902883e869a`; project state `98de652acc8d668127cd006711b8a37861ac51be`.
- No implementation code has been changed in this task yet.

## Prior work that must be audited, not blindly repeated
- v0.8.44 commit `fcc405950bca08877b1852f7c8a0f9d2bd298afa`: official Modrinth Maven fallback for selected missing CDN artifacts, SHA-512 verification, trusted URL checks and traversal rejection.
- v0.8.45 commit `25bf6e94f3e77883e952f3272d9a1801ce9f0fad`: opt-in same-project recovery for pinned dependency 404/410, including explicit approval and skipping known-broken releases.
- v0.8.46 commit `885ca76c8fd7e57f8a053bff16913f8a9ba5a04e`: generic per-project exact/compatible/pinned version selection for recursive required and optional dependencies.
- Main history subsequently reached v0.8.48. The user's report that dependency installs still fail is not resolved by the existence of these commits; reproduce and locate the remaining failure.

## Current checkpoint
- [x] Plan divided into seven gated plans and saved in `docs/MOD_DOWNLOADER_ROADMAP.md`.
- [x] Working branch created.
- [ ] Plan 0: audit current implementation and reproduce failures.
- [ ] Plans 1–6: downloader resolver, transfer, UI, transaction and validation.
- [ ] Plan 7: Minecraft version manager.
- No code implementation or APK build has been performed for this task.

## Known architectural entry points from initial inspection
- `ModrinthCatalog.kt`: Modrinth v2 search/version metadata, dependency counts, downloadable file metadata and SHA-512 parsing.
- `ModInspector.kt`: reads Fabric mod IDs, required dependencies and provided IDs from JAR metadata without executing JARs.
- `ServerRestoreCommit.kt`: existing staged restore/rollback pattern worth studying for transactional mod installation.
- `MainActivity.kt`: large Android UI and current Modrinth entry points; inspect exact install flow before editing.
- Root `SESSION_STATE.md`, `PROJECT_STATE.md` and `AGENTS.md` were not found on the baseline when checked; this task adds persistent state files.

## Next action
Complete Plan 0: locate the actual dependency resolver/downloader classes and tests, inspect current `main` and compare the v0.8.44–v0.8.46 behavior, then write a reproducible failure matrix before changing implementation.

## Evidence standard
Record exact commands/tool results and commit SHAs. Separate unit-test, Android-build, emulator, network-integration and real-device evidence. Do not claim a fix is complete until the relevant failure is reproduced before the fix and passes after it.
