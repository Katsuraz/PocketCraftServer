# PocketCraft Expansion Roadmap

Status: planning / specification phase. Do not build or publish an app release, start implementation, or schedule repeated device testing until the feature inventory, architecture, specifications, and acceptance criteria are complete. Preserve the existing Kotlin Android application and its current functionality; this is an expansion, not a rewrite.

## Goals

1. Add safe world maintenance and selective regeneration for multiplayer servers.
2. Reach feature parity with the current Anvil-MC Android server-manager feature set, then improve usability, automation, safety, and transparency with an original PocketCraft implementation.
3. Make Playit-based hosting and joining a guided, near-one-tap experience, reusing and hardening the existing experimental embedded Playit agent and Play Together flow.
4. Adopt GitHub Spec Kit as the requirements-to-implementation workflow.

Reference research:
- Anvil-MC current changelog: https://anvil-mc.com/changelog
- Anvil-MC Android feature overview: https://anvil-mc.com/minecraft-server-app-android
- Mod/plugin management: https://anvil-mc.com/blog/manage-minecraft-mods-plugins-android
- Server automation: https://anvil-mc.com/blog/server-automation-sleep-when-empty
- Remote dashboard: https://anvil-mc.com/blog/minecraft-server-web-dashboard
- GitHub Spec Kit: https://github.com/github/spec-kit

## Product constraints

- Keep PocketCraft native Kotlin for Android and build on the existing repository.
- No Termux dependency.
- Keep the existing Fabric-first use case and current server/world data compatible.
- Never claim a server, tunnel, Java listener, Geyser listener, or Bedrock route is ready based only on a process being alive. Use explicit readiness and external connection checks.
- Do not expose Playit credentials, claim tokens, private tunnel secrets, or account passwords in logs, UI, exported diagnostics, or Git.
- Treat destructive operations as reversible by default: stop server, create and verify backup, preview scope, require confirmation, execute, verify, and provide rollback.
- Keep the app usable with partial feature availability; explain unsupported provider/server capabilities rather than silently failing.
- Keep feature work in planning/specification until the complete planned scope is integrated. Then perform one consolidated build and test cycle, followed by focused device/network validation.

## Workstream A — World maintenance and selective regeneration

### A1. World safety foundation
- Detect active world, dimension folders, region files, entity data, POI data, player data, datapacks, and world-generation configuration.
- Provide full-world backup and restore with integrity verification, progress, cancellation, and clear storage estimates.
- Backups must include all dimensions and relevant world metadata, not only the Overworld region folder.
- Stop the server cleanly and confirm process exit before any world mutation.
- Preserve the original world as a rollback point; never overwrite the only copy.

### A2. Chunk and region tools
- Integrate or implement a tested MCA-compatible region/chunk inspection layer.
- World map / chunk grid with dimension selector, coordinates, region boundaries, inhabited/modified metadata where available, and selection preview.
- Select chunks/regions for regeneration by map selection, coordinate/radius, or filters.
- Protected areas for bases, farms, storage, spawn, villages, and user-defined claims.
- Preview exact affected chunks and estimate backup/storage/time before execution.
- Regenerate selected chunks so Minecraft recreates them using the current seed and current world-generation datapacks/mods.
- Clearly explain that untouched chunks keep their old terrain and chunk borders can create seams.
- Do not promise preservation of structures that cross into deleted chunks. Protection must operate at chunk granularity and show boundary warnings.
- Offer separate Overworld, Nether, and End operations; dimension support must be detected rather than assumed.
- Detect modded dimensions and unknown region layouts; block unsafe operations unless the format is understood.
- Post-operation verification, rollback from backup, and operation history.

### A3. Preserve progress
- Keep playerdata, advancements, stats, and global metadata intact by default.
- Preserve builds, containers and their contents, entities, villagers, block entities, and POI by protecting their containing chunks.
- Explain that a chest's contents are preserved only when its chunk is preserved; moving player inventories is not a substitute for preserving world containers.
- Provide optional structure export/import as a separate future-safe workflow, with block entities and entities explicitly scoped. Do not imply arbitrary structure migration is lossless.
- Handle player data and dimension folders carefully when changing or replacing world folders.

### Acceptance criteria
- A dry-run shows every affected chunk and protected chunk before deletion.
- No destructive operation can run while the server is active.
- A verified backup is mandatory and rollback is available.
- Tests cover cross-region structures, containers, villagers, entities, player inventories, Nether/End, modded dimensions, interrupted operations, and corrupt/missing region files.
- The app reports what it preserved and what it cannot guarantee.

## Workstream B — Anvil-MC capability inventory and PocketCraft improvements

Build a traceable feature matrix from the current Anvil-MC changelog, product pages, and release notes. Recheck upstream periodically because the feature set changes. Implement original PocketCraft UX and code; do not copy proprietary assets, branding, or source code.

### B1. Server creation and software
- Guided server setup and setup checklist.
- Vanilla, Fabric, Quilt, Forge, NeoForge, Paper, Spigot/Purpur and other compatible server platforms where Android runtime and device constraints allow.
- Custom server JAR support with compatibility and integrity checks.
- Version picker showing newest supported Minecraft version per server platform.
- One-tap game-mode/world templates (Survival, Creative, SkyBlock, OneBlock, AcidIsland, CaveBlock, etc.) where legitimate server-side templates exist.
- Modpack import/install from supported sources with dependency resolution, client-only filtering, checksums, overrides, and compatibility warnings.
- Java runtime selection/management and server memory/startup arguments with device-safe limits.

### B2. Add-on and content management
- Mod, plugin, datapack and modpack browser using supported provider APIs (including Modrinth; CurseForge only through authorized API access).
- Install, update, disable/enable without deleting, remove, inspect dependencies, and identify required add-ons that are disabled or missing.
- Batch updates and compatibility-aware Minecraft/server-loader migration.
- Changelog, version diff, update pinning, rollback, and backup-before-update.
- Queue installs before server creation and resolve dependency conflicts before applying.
- Never silently replace incompatible content; show client-side/server-side requirements.

### B3. Server operation and administration
- Live console with search, filters, longer history, command history, copy/export, and safe command execution.
- Player management: online/history, whitelist, operators/admins, kick/ban/unban, playtime and useful player/world statistics.
- Plain-language editors for server.properties and supported YAML/JSON/TOML/properties files, with search, validation, syntax highlighting, and safe backups.
- File manager: upload/download, multi-select, rename, move, delete, unzip, ZIP export, folder actions, and safeguards while server is running.
- World browser/map and per-world settings.
- Share cards, Java address, Bedrock address/QR when verified, server icon/MOTD builder.
- Live CPU, memory, storage, TPS/MSPT, player count and process/network health when measurable.
- Startup/shutdown progress, stalled-start detection, crash diagnosis, actionable fixes, and device thermal/battery/memory explanations.
- RCON/remote dashboard only with secure authentication, explicit opt-in, and least privilege; never enable insecure RCON by default.

### B4. Backup, restore and maintenance
- Deliver the complete feature set in [BACKUP_RESTORE_SPEC.md](BACKUP_RESTORE_SPEC.md); this is a dedicated specification and acceptance-test source.
- Destinations: local/offline app storage and optional user-owned Google Drive using least-privilege OAuth; keep provider adapters replaceable and do not proxy user backups through PocketCraft servers.
- Triggers: manual Back up now, clean server stop, sleep transition, scheduled interval/daily backups while online, and mandatory pre-operation snapshots before restore, regeneration, version migration, and bulk add-on updates.
- Live snapshots must use a verified server-aware save/freeze sequence (for supported Java servers: save-off, save-all flush, copy, save-on even after failure). Unknown/unsupported servers fall back to a clean stop; never label an unsafe live copy consistent.
- Profiles: world-only, server configuration + world, and portable server bundle with versioned manifest. Include all detected dimensions, player data, configs and datapacks; record add-on versions/hashes and reacquisition sources. Explicitly exclude credentials, Playit tokens, OAuth tokens, private keys and signing keystores.
- Integrity: streamed archive creation, versioned manifest, SHA-256 file checksums, partial-file staging, archive verification, safe cancellation and memory-bounded operation on low-RAM phones.
- Cloud transfers: resumable upload/download, retry/backoff, Wi-Fi-only and optional charging-only controls, quota reporting and offline local backups.
- Retention: configurable count/age/space policy, pinned backups, preview before deletion, and never delete the only verified backup.
- Restore to same/other/new server; stop and verify process exit, create a verified pre-restore snapshot, stage and validate extracted files, atomically swap, preserve old world separately and provide undo.
- Add-on-only backup: Mods only, Datapacks only, or both, with optional related configs; explicitly exclude all world/player/dimension data and support safe restore into a selected server/world.
- Import/export worlds and server bundles with ZIP path traversal, symlink, duplicate-path and decompression-bomb protections.

### B5. Automation
- Scheduled saves, restarts, announcements and console commands.
- Optional sleep-when-empty and wake-on-join only where the hosting/network architecture can support it reliably.
- Startup tasks and health checks; automatic recovery must have retry limits and avoid restart loops.
- Automation history, notifications, quiet hours, and per-server enable/disable controls.
- Battery, thermal, memory and Android background-execution constraints surfaced honestly.

### B6. UX and quality
- Guided onboarding, contextual help, one-tap common actions, setup checklist, per-server overview and settings.
- Server-specific icons, status cards, themes, accessibility and tablet/web-friendly management.
- Optional dashboard from another device with authenticated pairing.
- Clear free/offline/provider-dependent capability labels; no fake success states.
- In-app update checks and safe signed APK update flow retained and improved.

### B7. Anvil-MC changelog tracking
Create a living comparison matrix with columns: Anvil capability, source/release, PocketCraft status (existing/planned/unsupported), implementation design, Android constraints, acceptance tests, and last reviewed date. Include major and minor capabilities from the full changelog, not just marketing highlights. Revisit the changelog before each planning milestone.

## Workstream C — Playit-first Play Together experience

Build on existing PocketCraft embedded Playit Android agent experiment and Play Together flow; do not replace working code without a compatibility review.

### C1. Guided first-time setup
- Detect whether Playit agent exists, is executable, authenticated/claimed, running, and has assigned tunnels.
- Single guided flow: check Java server readiness, start server, start/claim Playit agent, provision or guide creation of tunnels, configure Geyser when requested, validate endpoints, and show share actions.
- Browser-based Playit account approval; never ask for or store Playit account password.
- Explain each permission and provider handoff in simple language.
- Resume interrupted setup and retain non-secret progress.

### C2. Tunnel orchestration
- Java: TCP tunnel to configured server port.
- Bedrock cross-play: Geyser/NetherNet configuration and the provider's supported TCP/UDP or NXS requirements, verified against current Playit capabilities.
- Automatically detect server ports and configuration; no hardcoded assumptions.
- Use official supported agent/API interfaces only. If automatic tunnel allocation is not available, open the exact provider setup instructions and import supported configuration safely.
- Securely store credentials in Android Keystore-backed storage where possible; redact secrets from logs and diagnostics.
- Stop/restart tunnel lifecycle with server lifecycle and recover from transient disconnects.
- Do not display a public address as "Ready" until the local listener, tunnel mapping, and an external reachability check pass.

### C3. Join flow for players
- Share Java hostname/port and Bedrock address/port separately.
- Bedrock QR code and copy/share cards only when a verified Bedrock endpoint exists.
- Generate a simple invite/instructions page for friends with platform-specific steps.
- Detect LAN vs internet path and guide the host to the correct one.
- Optional connection test from a remote vantage point where service infrastructure permits; otherwise label status as unverified.
- Troubleshooting for claim/auth, agent, tunnel allocation, NAT/mobile carrier, TCP/UDP, Geyser, NXS signaling and firewall issues.

### C4. Reliability and controls
- Tunnel status state machine, health checks, reconnect backoff, notification controls and diagnostics.
- Keep server-ready, Geyser-listening, tunnel-assigned and externally-reachable states distinct.
- No automatic public exposure without clear user action and whitelist/authentication warning.
- Test on actual Android devices and separate networks only after feature integration is complete.

## Workstream D — GitHub Spec Kit

Adopt the official GitHub Spec Kit workflow for all substantial PocketCraft features:
- Constitution: product principles, safety, compatibility, privacy, Android constraints, no false readiness, and the planning-before-build rule.
- Specify: user stories, scenarios, requirements, edge cases and acceptance criteria.
- Plan: architecture, interfaces, data migration, dependencies, security, performance and Android lifecycle constraints.
- Tasks: small dependency-ordered implementation tasks with test requirements.
- Analyze: cross-check specs, plans and tasks for gaps, ambiguity and contradictions before implementation.
- Implement only after specifications are approved and the complete integrated scope is ready for the consolidated build/test cycle.

Official project and installation guidance: https://github.com/github/spec-kit
Initialize using the official Specify CLI instructions from the upstream repository; do not hand-copy stale templates or invent commands. Commit the generated .specify constitution/templates/scripts and project AGENTS.md once initialized. Keep specs in the repository under the official Spec Kit directory structure.

## Proposed delivery phases

1. **Research and inventory:** inspect PocketCraft current code, current Anvil-MC changelog, Playit agent/API, Geyser/NetherNet requirements, Android execution constraints, and current Spec Kit release.
2. **Constitution and feature matrix:** initialize Spec Kit, define PocketCraft constitution, create the full Anvil parity matrix, and record existing implementation vs gaps.
3. **Architecture and safety design:** define world backup/regeneration engine, server lifecycle, add-on/update engine, automation scheduler, Playit orchestration, security boundaries, storage and migration.
4. **Complete specifications:** create feature specs and acceptance criteria for all workstreams; run Spec Kit analysis and resolve conflicts.
5. **Integrated implementation:** implement the planned scope in dependency order without publishing incremental APKs or asking for repeated device tests.
6. **Consolidated verification:** run unit/integration/CI checks and one planned device validation campaign; test world preservation, update rollback, Playit Java and Bedrock routes, and app upgrades.
7. **Release readiness:** documentation, migration/backup guide, privacy/security review, release signing verification, changelog and recovery instructions.

## Current known PocketCraft baseline to verify before implementation

Existing repository documentation describes a Kotlin Android app with Fabric server setup, Java runtime installer, process host/console, mod import and Modrinth browsing, world ZIP import/export, server settings, Geyser/Floodgate setup, embedded experimental Playit agent, Play Together guided flow, Android Files integration, GitHub Actions APK build, and signed GitHub Releases updater. Several network, native Android WebRTC/NetherNet, Playit claim/tunnel and real-device behaviors have historically been experimental or unverified. Treat code and latest CI/device evidence as authoritative; README claims alone are not proof of working behavior.

## Non-goals / guardrails

- Do not clone Anvil-MC branding, visual assets, proprietary code, or private APIs.
- Do not silently migrate or regenerate worlds.
- Do not promise seamless terrain regeneration across chunk boundaries.
- Do not expose Playit tokens or passwords.
- Do not start an app build or repeated device test during the planning/specification phase.


---

# Research expansion — reviewed 2026-12-21

This section expands the roadmap using Anvil-MC's full public changelog (47 releases, latest listed v2.3.8 on Dec 16, 2026), its product overview, the official Playit agent/API documentation, and the current GitHub Spec Kit documentation. This is a research snapshot, not a claim that every upstream feature is technically or commercially reproducible.

## Workstream B additions — full parity checklist from the changelog

### B8. Server lifecycle, shortcuts and resilience
- Live startup stages and progress notifications, with learned duration estimates only when enough historical samples exist.
- Stop while starting, graceful stop progress, forced-stop fallback with explicit warning, and correct handling of intentional `/stop` exits.
- Detect stalled boot separately from a running process; offer safe stop and diagnostic actions.
- Optional bounded crash auto-restart with exponential backoff, crash-loop detection, cooldown, and a maximum restart count.
- Preserve tunnel address across restart where provider configuration permits; never promise address persistence for ephemeral allocations.
- Duplicate/clone a server safely, with explicit choices for world, settings, mods, and identity.
- Home-screen widget, Android Quick Settings tile, and app shortcuts for start/status/online-player count, subject to Android background restrictions.
- Server join/leave notifications and milestone notifications, configurable per server.
- Warn and require confirmation before stopping a server with active players.

### B9. Storage and transfer
- Per-server and global storage dashboard: worlds by dimension, backups, mods, plugins, datapacks, logs, caches, temp files, runtime and app data.
- Safe one-tap cleanup suggestions with exact path, size, age, and impact preview; never delete worlds or configs automatically.
- Search all folders; sort by name/date/size; multi-select; cut/copy/paste; move across server roots; undo trash/deletion.
- Upload/download individual files and whole folders; share individual files; ZIP export; safe in-place extraction.
- Restore a backup as the active world while preserving the previous world separately and offering undo.
- Direct phone-to-phone server transfer over a local connection, with pairing, authenticated session, resumable transfer, integrity manifest, free-space check, and no mandatory cloud intermediary.
- Optional cloud backup targets through supported connectors/providers, with resumable uploads, Wi-Fi-only mode, retention and restore-to-same/new-server workflows.
- Transfer and backup profiles must include all dimensions, player data, server config, content manifests and metadata as selected; clearly report excluded data.

### B10. Server setup, gameplay and presentation
- Unified creation flow with server name/software/version first, then smart defaults and an advanced setup path.
- Capability-aware server software catalog: Vanilla, Fabric, Quilt, Forge, NeoForge, Paper, Spigot, Purpur, compatible custom JARs and any other supported software; list only combinations validated for the device/runtime.
- Show each software's newest compatible Minecraft version and Java requirement; cross-play mode filters versions incompatible with current Geyser/Bedrock protocol.
- Game mode/world templates: Survival, Creative, Superflat, Amplified, SkyBlock, OneBlock, AcidIsland, CaveBlock, and other templates only where legal, maintained server-side packs exist.
- World pre-generation with dimension, radius, seed, world type, datapacks/mods, disk estimate, time estimate, cancellation and server-safe execution.
- Gameplay settings and gamerule presets (Default, Relaxed, Builder), with custom presets and preview of changed rules.
- MOTD/server-list editor with live color preview, icon/favicon selection, and safe validation.
- Server cards with unique user-selected/generated icon, world size, uptime, last-online, peak players and current players.

### B11. Player experience and moderation
- Player directory with online, historical, whitelist, operators/admins and banned views.
- Playtime, first/last seen, UUID/XUID where supported, world statistics and Bedrock/Java identity mapping.
- Quick kick, ban, unban, whitelist and operator actions with confirmation and audit trail.
- Join-request inbox when whitelist rejects a player; approve/deny with one tap where protocol and server support allow.
- Bedrock whitelist/Xbox identity handling through supported Geyser/Floodgate interfaces.
- Command autocomplete for player names and common commands, respecting server software and permissions.
- Optional player join/leave notices and active-player heads/icons.
- Never expose authentication tokens, private IPs or sensitive player information in share cards.

### B12. Observability, performance and crash intelligence
- Live and historical CPU, process RSS/heap, device memory pressure, TPS/MSPT, player count, disk usage, network throughput, uptime and temperature where Android APIs expose reliable values.
- Short-range and longer-range charts, sampling cadence controls, data retention and export.
- Tap a metric to open a detailed chart with exact sampled values.
- Benchmark wizard for the device/runtime/server software; repeatable test world and clear methodology.
- Performance profiles with explainable JVM flags and server settings; never blindly apply desktop flags to Android or unsupported Java versions.
- Android-aware CPU scheduling, thermal warnings, battery/Doze/background restrictions, Wi-Fi performance lock where justified, and low-memory safeguards.
- Estimate memory requirements before installing modpacks; warn when device capacity is insufficient.
- Crash analyzer with local parsing first, known-signature matching, suggested fixes and optional AI-assisted explanation only after explicit consent and log redaction.
- Quick-fix actions must show the exact proposed change, create a backup, validate compatibility and allow undo.
- Startup/shutdown/crash reports with diagnostic bundle export that redacts credentials and private data.
- Track performance regressions across app/server updates.

### B13. Remote dashboard and collaboration
- Browser-based dashboard with live server status, console, player list, metrics, file manager, start/stop/restart and selected settings.
- Secure device registry for multiple PocketCraft hosts and servers.
- Pairing flow with one-time code/QR, trusted device list, expiry, revocation and per-device permissions.
- Share management access with trusted collaborators using role-based permissions (view, console, files, player moderation, lifecycle); owner-only destructive actions by default.
- Remote management should work over a secure authenticated channel and must not require opening an unauthenticated RCON port to the public internet.
- LAN-only dashboard mode and optional internet relay mode must be clearly distinguished.
- Audit log for remote commands, file changes, permissions and lifecycle actions.

### B14. Updates and compatibility intelligence
- Separate app update, server software update, Java runtime update, mod/plugin/datapack update, Geyser/Floodgate update and Playit agent update channels.
- Check for updates automatically but apply only after explicit review or a user-defined safe policy.
- Version compatibility matrix covering Minecraft version, loader/server software, Java runtime, mod/plugin/datapack release, Geyser protocol and Bedrock client protocol.
- Before server upgrade, list every add-on with compatible update, no compatible build, unknown status, or dependency conflict.
- Disable incompatible add-ons without deleting files/configs; preserve prior versions for rollback.
- Dependency resolver with required/optional/incompatible/circular dependency detection and batch install.
- Pin versions, hold back risky updates, compare release notes and show changed files.
- Update Geyser only to versions known to work with the installed app/runtime and current server protocol.
- Validate checksums/signatures where upstream provides them; never invent verification metadata.
- Stage updates in a separate directory, verify startup, then commit or roll back.
- Update checks must not silently downgrade Minecraft or server software.

### B15. Localization, feedback and onboarding
- Guided interactive tour that can be replayed.
- Context-sensitive help and troubleshooting guide, including "Can't Join?" diagnostic wizard.
- Localization architecture with Filipino (Tagalog) and English first-class, plus scalable translation files.
- In-app changelog, announcements, bug report and feature request submission with user review before sending.
- Optional diagnostic sharing with explicit consent and redaction preview.
- Accessibility: scalable text, contrast, screen-reader labels, reduced motion, touch targets and offline help.

## Workstream C additions — Playit integration reality and design

Official Playit materials describe a client-side agent that maintains tunnels, supports Minecraft Java, Minecraft Bedrock (RakNet), Minecraft Bedrock (NetherNet), UDP and other protocols. The official agent repository currently identifies the 2.0.x line as latest and lists 1.2.x and 2.0.x as non-deprecated release lines. PocketCraft must track the current official release and supported Android ARM64 build path rather than pinning the old experimental version forever.

### C5. Agent lifecycle and compatibility
- Create a versioned agent adapter with a capability manifest, supported architecture/ABI, minimum Android version, protocol support and checksum.
- Pin releases by version and verified checksum; provide staged update and rollback.
- Parse structured agent status where available; do not depend solely on fragile human-readable console strings.
- Claim/approval flow with browser handoff; keep agent secret in private app storage with restrictive permissions and redact it everywhere.
- Reconnect with bounded backoff, distinguish authentication failure from transport failure, and preserve useful diagnostics.
- Stop and remove agent cleanly; explain that removing credentials disconnects the agent from its Playit account.
- Confirm the official agent's license and redistribution requirements before bundling each release.

### C6. Tunnel provisioning and provider boundary
- The public Playit API documentation reviewed here exposes scoped Premium API operations for firewall rules and assigning firewalls to tunnels. It does not establish a general public API for creating arbitrary tunnels or allocating free tunnel addresses.
- Therefore, do not assume PocketCraft can create/allocate every tunnel via API. First use supported agent/account flows; where tunnel creation requires the Playit dashboard, guide the user there and import/configure only documented settings.
- Separate Playit agent authentication from Playit API keys. API keys are high-impact secrets and should not be required for basic hosting.
- If optional API integration is ever used, request minimum scopes, store keys securely, explain paid/account requirements and never place keys in source control.
- Support free and paid provider limitations transparently, including protocol availability, region choices, address/session behavior and bandwidth/voice-chat constraints as published by Playit.
- Do not advertise an arbitrary tunnel region or latency advantage without current provider evidence.

### C7. Network and join verification
- Verify local Java TCP listener and configured server port.
- Verify Bedrock Geyser/NetherNet listener and the actual transport/protocol combination required by current Geyser and Playit.
- Validate assigned tunnel target/port, agent health and provider status separately.
- A remote test from a separate network is required before showing "Internet reachable"; if no independent probe is available, show "Tunnel assigned — not externally verified".
- Handle carrier-grade NAT, mobile network restrictions, VPN conflicts, captive portals, IPv4/IPv6 and changing networks with specific diagnostics.
- Add optional latency/loss probes to selected public endpoints, without presenting them as a guarantee of Minecraft gameplay latency.
- Keep Java and Bedrock join instructions separate. Voice chat and other extra UDP services require separate documented tunnels and provider capability checks.
- Connection troubleshooting wizard gathers platform, address type, error message, server readiness, Geyser status, agent status and tunnel status, then gives ordered safe fixes.

## Workstream D additions — current Spec Kit workflow

The official Spec Kit documentation now describes more than a fixed specify/plan/tasks sequence. It supports reusable processes, integrations, extensions, presets, workflows and project-local overrides. The SDD path includes constitution, specify, plan, tasks, implement and converge, with analyze/clarify/checklist available as quality gates. Use the official current templates and commands rather than maintaining a hand-made imitation.

- For the existing non-empty repository, follow the official existing-project guide and initialization instructions. Back up/commit existing files first; use `specify init --here --force --non-interactive --integration <chosen-agent>` only after reviewing the merge behavior.
- Install Specify CLI using the official current route (PyPI or a pinned Spec Kit release), verify with `specify version`, and periodically run `specify self check`.
- Choose the integration based on the actual coding agent that will work on PocketCraft. Do not assume GitHub Copilot if the project uses a different agent.
- Generate and commit official scripts, templates, agent integration files and memory files. Our existing constitution is a project draft; reconcile it with the official generated structure rather than treating our manually-created folder as a complete Spec Kit installation.
- Use `/speckit-constitution`, `/speckit-specify`, `/speckit-clarify`, `/speckit-plan`, `/speckit-tasks`, `/speckit-analyze`, `/speckit-checklist`, `/speckit-implement`, and `/speckit-converge` as supported by the selected integration.
- Require a cross-feature integration spec for shared world storage, server lifecycle, updates, backups, tunnel lifecycle, notifications, security and data migration.
- Use Spec Kit convergence to compare the implemented code against accepted specifications and append remaining tasks; do not treat a green build as proof of specification completion.

## New cross-cutting requirements

- **Capability matrix:** each server software, Android ABI, Java version, Minecraft version, loader, Geyser protocol and tunnel transport combination has an explicit supported/experimental/unsupported status.
- **Offline-first administration:** core local server controls, file management and backups should remain usable without cloud login; provider-backed features explain their internet requirement.
- **No lock-in:** world/server export must be documented and restorable outside PocketCraft using standard formats where possible.
- **Power-aware scheduling:** automation must account for Android foreground service rules, Doze, OEM process killing, charging state, temperature and storage pressure.
- **Privacy by default:** local diagnostics first; cloud/AI processing opt-in; redaction preview before any upload.
- **Failure injection:** test interrupted downloads, partial ZIP extraction, low storage, process kill, power loss, network changes, agent restart, tunnel expiry, bad mod dependencies, failed updates and restore interruption.
- **Accessibility and Filipino usability:** use concise plain-language explanations and Filipino localization support; do not make critical recovery instructions dependent on English-only jargon.

## Updated feature audit matrix categories

The Anvil comparison must now include all categories below, not just server start/stop and mods:
1. Server software, versions, JARs, game modes and world generation.
2. Guided setup, onboarding, smart defaults and in-app tour.
3. Mod/plugin/datapack/modpack browsing, dependency management and version migration.
4. Crossplay, Geyser, Floodgate, NetherNet, Bedrock whitelist and protocol compatibility.
5. Playit tunneling, region/plan limitations, reconnect and address lifecycle.
6. Console, command autocomplete, logs, crash analysis and quick fixes.
7. Player directory, permissions, moderation, join requests and notifications.
8. World map, metrics, benchmark and performance mode.
9. Backups, restore, scheduled backup, cloud backup and phone-to-phone transfer.
10. File manager, archive tools, undo, cross-server operations and storage cleanup.
11. Automation, sleep/wake, scheduled commands, restart-after-crash and player-aware actions.
12. Remote dashboard, trusted devices, shared access and audit trail.
13. App/server/add-on/runtime updates, release notes, rollback and signing.
14. Widgets, shortcuts, invite images/QR, MOTD, server icons and UX polish.
15. Localization, feedback, announcements, help and troubleshooting.

For each entry, record the exact upstream release/date/source, current PocketCraft implementation evidence, gap, technical constraints, proposed improvement, acceptance test and review date.


## Additional recommended capabilities

The following additions are accepted into scope and are sequenced in [BATCH_PLAN.md](BATCH_PLAN.md) to avoid duplicate engineering:
- **Backup health checker:** verify manifests/checksums, detect incomplete/corrupt archives, show restore readiness, and warn about low storage.
- **Mod/datapack profiles:** named configurations, compare/switch/duplicate/rollback, with shared dependency and compatibility resolution.
- **Server recovery center:** log-based crash/startup diagnosis, recent-change correlation, safe repair suggestions, and optional bounded auto-restart.
- **World protection:** external-change detection, destructive-operation guards, pre-operation snapshots, dry-runs and rollback.
- **Storage manager:** categorized usage and preview-first cleanup; never auto-delete worlds or the only verified backup.
- **Server presets:** capability-aware setup/configuration presets for supported server platforms.
- **Mod compatibility center:** loader/version/dependency/client-vs-server/conflict checks shared by install, update, restore and profile switching.
- **Activity history:** auditable timeline for lifecycle, add-on, configuration, backup, restore and cleanup operations.

All additions use the shared operation/safety architecture. This is intended to reduce duplicated code and repeated testing, not expand the app without limits.


## Workstream E — Interface, navigation and interaction experience

Treat interface design as a first-class part of the product specification, not a final coat of paint. The detailed work is scheduled as Batch 10 and Batch 11 in [BATCH_PLAN.md](BATCH_PLAN.md), after the feature and shared architecture decisions are known.

- Audit existing PocketCraft screens and preserve proven workflows; avoid redesign churn for its own sake.
- Define the information architecture and navigation model around server context and the user's common tasks.
- Map complete user journeys for server setup/lifecycle, Play Together, add-ons, players/console, backup/restore, recovery and world maintenance.
- Create a reusable design system covering Woodland and Midnight themes, typography, spacing, colors, icons, surfaces, status indicators, components and lightweight motion.
- Specify every important screen state: initial/loading, empty, ready, running, offline, permission denied, progress, warning, failure, recovery and confirmation.
- Design phone-first wireframes for core flows and a consistent component library before implementation; include tablet adaptations where useful.
- Make navigation predictable: clear primary destinations, contextual actions, back behavior, persistent server identity, search/filter and no dead ends.
- Prioritize responsive touch feedback, readable information hierarchy, accessible controls, scalable text, contrast, screen-reader labels and Filipino-ready localization.
- Keep rendering lightweight for lower-end Android devices; avoid heavy blur, constant animation and unnecessary decorative effects.
- Include usability acceptance criteria, not just screenshot appearance: common tasks should take few steps, destructive actions must be clear, and users should always understand server state and action progress.
