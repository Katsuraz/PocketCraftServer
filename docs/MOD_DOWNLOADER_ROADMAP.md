# PocketCraft Mod Downloader Reliability + Server Version Manager

## Goal

Make installing a Modrinth Fabric mod reliable when it has required or optional dependencies, then add a safe Minecraft server version updater. A successful operation must install a complete, verified dependency set or leave the existing server unchanged.

## Work plan and gates

### Plan 0 — Baseline audit and failure reproduction

**Initial source-audit findings (not yet reproduced as the user's exact runtime failure):**
- `WebsiteModInstaller.installFile()` reports success if a target filename already exists, without validating the existing JAR's Fabric mod ID or requested version. Same-name collisions can therefore mark a dependency complete when the wrong artifact is present.
- Dependency JARs are committed incrementally into the live `mods` directory. Failure cleanup removes new JAR filenames only; it is not a staged transaction and cannot safely replace/restore existing artifacts.
- Opt-in pinned dependency recovery is only triggered by HTTP 404/410. An existing pinned version that is incompatible with the current Minecraft/Fabric version is filtered out and does not automatically enter that recovery flow.
- `download()` has no bounded retry/backoff for 429, 5xx or transient I/O failures.
- Installed Fabric mod IDs are compared with Modrinth project slugs/IDs, which are not guaranteed to be equal.
- These findings require deterministic regression tests and real dependency-bearing reproduction before they are treated as root cause.
- Audit the current `main` implementation and compare it with prior dependency work in v0.8.44, v0.8.45 and v0.8.46.
- Trace the complete path: selected parent release -> dependency metadata -> recursive project/version resolution -> file selection -> download -> hash verification -> staging -> install/rollback.
- Identify the exact failing stage from code, logs, tests and reproducible fixtures. Do not assume every failure is a CDN 404.
- Build a failure matrix: missing project/version, pinned version unavailable, Maven fallback unavailable, redirect/HTTP errors, rate limits, timeout/partial body, invalid hash, cycles, duplicate IDs, conflicting versions, missing required dependency and optional dependency.
- **Exit gate:** each known failure has a reproducible test or a documented reason it cannot yet be reproduced.

### Plan 1 — Dependency graph resolver
- Represent each selected release and dependency as a graph node with project ID, dependency type, requested version, selected version, loader/game-version constraints and source.
- Resolve required dependencies recursively; detect cycles and deduplicate by project/mod identity.
- Respect Modrinth dependency types: required, optional, incompatible and embedded where metadata provides them.
- Detect conflicts between exact pinned releases and dependencies already installed; inspect Fabric mod IDs and `provides` metadata.
- Never treat a missing metadata result as proof that a dependency is optional or compatible.
- **Exit gate:** deterministic graph tests cover nested chains, shared dependencies, cycles, duplicates, conflicts and missing required nodes.

### Plan 2 — Version and source selection
- Keep the parent release pinned unless the user explicitly changes it.
- For every dependency, support exact pinned release, compatible automatic selection, manual version choice, and skip only when optional.
- Filter candidates using the selected Minecraft version, Fabric loader, server environment and dependency constraints; distinguish incompatible from unknown.
- Use official Modrinth APIs/CDN and only metadata-derived, trusted official Maven fallback locations where supported.
- Do not silently replace a pinned dependency. If the exact file is unavailable, explain the failure and offer same-project alternatives for explicit approval.
- **Exit gate:** tests prove version choices are deterministic and no cross-project or unsafe artifact substitution occurs.

### Plan 3 — Reliable downloads and verification
- Centralize file transfer for parent mods and dependencies.
- Handle HTTPS redirects safely, bounded connect/read timeouts, retryable status codes, 429/5xx backoff, interrupted transfers and partial files.
- Enforce trusted host allowlists, response-size limits, expected content length when supplied, and SHA-512/SHA-1/SHA-256 verification when authoritative hashes exist.
- Download to unique temporary files; never expose an incomplete file as an installed mod.
- Report which dependency failed and whether retry, official mirror, manual selection or cancellation is available.
- **Exit gate:** tests simulate HTTP 404/410/429/5xx, timeout, redirect, truncated body, bad hash and retry success.

### Plan 4 — Dependency review UI
- Show the complete dependency tree before installation, grouped into required, optional, already installed, incompatible, unknown and unavailable.
- Let the user choose a version per dependency and opt into same-project recovery when a pinned file is unavailable.
- Explain why a dependency is required and which parent mod needs it.
- Do not hide unresolved required dependencies or show success when only the parent mod downloaded.
- **Exit gate:** Android UI tests verify choices, warnings, cancellation and accurate progress/error reporting.

### Plan 5 — Transactional installation
- Stop the server before changing mods.
- Stage every selected artifact and verify all hashes before touching the live mods folder.
- Detect filename and Fabric mod-ID collisions before commit.
- Back up affected existing files; commit the whole dependency set as one transaction.
- If any move/rename fails, restore the previous state and remove staged files.
- Preserve configs and unrelated mods; never delete or replace an existing mod without explicit approval.
- **Exit gate:** injected failures at every commit step prove rollback leaves the original mods folder unchanged.

### Plan 6 — Integration and release validation
- Run JVM unit tests, Android build, emulator UI tests and controlled network integration tests.
- Validate real nested dependency examples, including the historical pinned Lithostitched recovery case and unrelated dependency graphs.
- Verify the final APK artifact and record test results; distinguish CI success from real-device success.
- **Exit gate:** all required tests pass and the release notes document known limitations.

### Plan 7 — Safe Minecraft server version manager
- Fetch current Minecraft release metadata dynamically; do not hard-code the release list.
- Check Fabric installer/loader and Java runtime requirements for the target version.
- Scan every installed mod and classify target-version support as compatible, incompatible, unknown or update available.
- Resolve mod updates through the same dependency resolver and downloader.
- Show a complete preflight report and require confirmation for mod replacement/removal or unresolved risks.
- Back up worlds, mods, configs, server properties and the current server launcher before changes.
- Stage and verify the complete update, install transactionally, run startup checks and retain rollback data.
- Never force an update when required mods cannot be resolved; offer to remain on the current Minecraft version.
- **Exit gate:** simulated update failures and startup failures restore the previous server state.

## Non-negotiable safety rules

1. No silent mod deletion, replacement, downgrade or cross-project substitution.
2. No incomplete download is ever installed.
3. A required dependency failure means the parent install does not report success.
4. Unknown compatibility is not the same as incompatible or compatible.
5. All network artifacts are verified before installation.
6. Existing server files remain unchanged unless the full transaction succeeds.
7. World backups precede Minecraft version changes because world formats may not be backward-compatible.

## Checkpoint protocol

Update `SESSION_STATE.md` after every completed plan or meaningful investigation. Update `PROJECT_STATE.md` when architecture, current branch, test status or next action changes. Each checkpoint must record:
- completed work and commit SHA;
- files changed;
- tests run and exact outcomes;
- unresolved failures and evidence;
- next single action;
- whether the result is code-reviewed, CI-verified, emulator-tested or real-device-tested.

Never mark a plan complete based only on a successful APK compilation.
