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
- Implementation has been committed on the working branch; see checkpoints below.

## Prior work that must be audited, not blindly repeated
- v0.8.44 commit `fcc405950bca08877b1852f7c8a0f9d2bd298afa`: official Modrinth Maven fallback for selected missing CDN artifacts, SHA-512 verification, trusted URL checks and traversal rejection.
- v0.8.45 commit `25bf6e94f3e77883e952f3272d9a1801ce9f0fad`: opt-in same-project recovery for pinned dependency 404/410, including explicit approval and skipping known-broken releases.
- v0.8.46 commit `885ca76c8fd7e57f8a053bff16913f8a9ba5a04e`: generic per-project exact/compatible/pinned version selection for recursive required and optional dependencies.
- Main history subsequently reached v0.8.48. The user's report that dependency installs still fail is not resolved by the existence of these commits; reproduce and locate the remaining failure.

## Current checkpoint
- [x] Plan divided into seven gated plans and saved in `docs/MOD_DOWNLOADER_ROADMAP.md`.
- [x] Working branch created.
- [x] Plan 0: source audit completed; exact user runtime failure still awaits a log or reproducible project/version.
- [x] Plan 0 source audit: inspected `WebsiteModInstaller.kt`, `ModrinthCatalog.kt`, `ModrinthDependencyRecovery.kt`, `ModrinthDependencySelection.kt`, `ModrinthStudioActivity.kt`, and historical dependency-fix diffs.
- [ ] Plan 0 live failure reproduction: no exact user failure log/project/version supplied yet; no network/device reproduction performed.
- [x] Saved likely failure points for targeted regression tests:
  1. `installFile()` treats any existing target filename as successful installation without verifying that the existing JAR is the requested artifact/version or even the same Fabric mod ID.
  2. Dependency downloads are committed directly into the live `mods` folder before the full graph succeeds; rollback is filename-based and only removes newly introduced JARs, not a staged all-or-nothing transaction.
  3. Pinned dependency recovery is limited to HTTP 404/410. A pin that exists but is filtered out for current Minecraft/Fabric compatibility does not get the same opt-in compatible-version recovery.
  4. `download()` has no bounded retry/backoff for transient 429/5xx/timeouts and writes directly to its cache destination rather than a separate partial file.
  5. Existing-mod detection compares Modrinth project slug/ID against Fabric mod IDs, which are not guaranteed to match; this can misclassify installed dependencies.
- Evidence status: code inspection only; these are concrete risk points, not yet proven to be the user's specific runtime failure.
- [ ] Plans 1–6: downloader resolver, transfer, UI, transaction and validation.
- [ ] Plan 7: Minecraft version manager.
- No code implementation or APK build has been performed for this task.

## Implementation checkpoint — dependency staging
- `installWithDependencies()` now downloads selected root/dependency JARs into a private cache staging directory before touching the server mods folder.
- Each staged JAR is checked with `ModInspector` for readable Fabric metadata and a valid mod ID.
- Rejects duplicate staged mod IDs, duplicate staged filenames, and collisions with already-installed Fabric mod IDs, even when filenames differ.
- Commit phase runs only after dependency resolution completes; if a move fails, files committed during that operation are deleted. Temporary staging is always cleaned.
- Removed a faulty shortcut that compared Modrinth project IDs/slugs directly with Fabric mod IDs; these are different identifier namespaces and could incorrectly mark dependencies as already installed.
- Commit: `089ff5635c185061194b03a9ea749c8a043944b8`.
- CI: `Verify Fabric API fallback downloads` run `48869282547` is in progress. This is an external smoke check, not the Android compile/test workflow. Android workflow only runs on `main`, tags, or pull requests.

## Implementation checkpoint — bounded download retry
- Added `ModDownloadRetryPolicy.kt` to retry only transient socket failures and HTTP 429/5xx with bounded 500 ms / 1 s / 2 s backoff.
- Updated `WebsiteModInstaller.download()` to write each attempt to a unique `.part-*` file, verify SHA-512 before promoting it, and discard partial data after failures.
- Added `ModDownloadRetryPolicyTest.kt` covering retryable statuses, socket failures, permanent 404/410/403 and checksum failures, and backoff bounds.
- Existing dependency-selection and recovery regression tests were found already present on the branch; they were not duplicated.
- Commits: `31dd5ff46eeaeae0198c61e476d55312b63d78af` (installer), `61784bc08b446405b1e702dd5f5a6bf7e6476009` (policy + tests), `a08fff494b7e8c66350faa886bb00e55189126f6` (nullable status guard).
- Tests/build: not executed in this environment. GitHub Actions lookup for the latest push commit returned no workflow runs. This is implementation committed, not build-verified.

## Known architectural entry points from initial inspection
- `ModrinthCatalog.kt`: Modrinth v2 search/version metadata, dependency counts, downloadable file metadata and SHA-512 parsing.
- `ModInspector.kt`: reads Fabric mod IDs, required dependencies and provided IDs from JAR metadata without executing JARs.
- `ServerRestoreCommit.kt`: existing staged restore/rollback pattern worth studying for transactional mod installation.
- `MainActivity.kt`: large Android UI and current Modrinth entry points; inspect exact install flow before editing.
- Root `SESSION_STATE.md`, `PROJECT_STATE.md` and `AGENTS.md` were not found on the baseline when checked; this task adds persistent state files.

## Next action
Next action: open a PR to trigger Android build/tests, inspect its results, then add automated tests for staging collision/rollback and run a real dependency-bearing mod install on device. Obtain the exact user failure log/project/version before claiming the original failure is reproduced.

## Evidence standard
Record exact commands/tool results and commit SHAs. Separate unit-test, Android-build, emulator, network-integration and real-device evidence. Do not claim a fix is complete until the relevant failure is reproduced before the fix and passes after it.


## CI failure investigation — 2026-12-12
- PR #35: https://github.com/Katsuraz/PocketCraftServer/pull/35
- Tested head before latest test-harness fix: `d0a7fa1ff5697df475ca777b8f0ed837aefeb544`.
- Android build job failed while compiling the optional upstream libdatachannel-java Android JNI. Its nested `conventions/settings.gradle.kts` could not resolve `dev.panuszewski.typesafe-conventions:0.11.1`. This is an upstream native-build dependency-resolution failure, not a Kotlin compile error in PocketCraft. The workflow still requires the JNI binary, so it remains a blocking build issue; do not silently disable the requirement or claim NetherNet support without the verified Android binary.
- Emulator UI job: 6/6 tests failed. Downloaded artifact `pocketcraft-emulator-ui-report` (artifact ID `16566912557`) and inspected screenshots/logs. Screens show PocketCraft activities rendering underneath a system dialog: “Pixel Launcher isn't responding”. The test runner then reports foreground package `android`, and UI selectors cannot reliably interact with the app. This is evidence of a hosted emulator/launcher ANR overlay, not evidence that the app activities crashed.
- Updated `PocketCraftUiSmokeTest.kt` to detect and dismiss the Pixel Launcher ANR “Wait” dialog before foreground/UI assertions. Commit: `6f92fc76c9da7d8ce13a563053f1158d5ed56447`. This is a test-harness mitigation only; must be re-run and verified.
- Next: inspect the new PR check runs. Separately resolve the pinned upstream WebRTC native build plugin failure without removing the required Android ARM64 JNI validation. Then run Android unit tests/build and emulator smoke tests. Downloader still requires an actual dependency-bearing mod integration test.


## Candidate-release rollback checkpoint — 2026-12-12
- Identified a concrete resolver bug during review: when a candidate parent release staged one or more dependencies but the parent JAR later failed (or a required dependency failed), those dependency JARs and their completed/staged-ID bookkeeping could leak into the next candidate attempt.
- Added candidate-scoped snapshots and rollback in `WebsiteModInstaller.installWithDependencies()`. A failed candidate now deletes only files staged during that candidate and restores the staged-ID, completed-project and install-summary sets before trying another candidate.
- Commit: `1ec981a9fa8bfe30131f13a33461c2f0acf70cb1`.
- Validation: not yet run against this exact commit. The preceding commit `621e9258064261a194ce04f76bb0e31b1713a532` passed Android build and emulator UI smoke tests (run `48917981178`), but that run does not validate this later source change.
- Remaining: add deterministic tests for candidate rollback and resolver graph cases; run CI on the exact current head; reproduce with a real dependency-bearing Modrinth mod on device. Do not mark downloader complete yet.
