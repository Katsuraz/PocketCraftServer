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
- Scheduled and manual backups, retention policies, storage estimates, resumable transfers, Wi-Fi-only controls.
- Backup before restore/update/regeneration; verify archive and manifest integrity.
- Restore is reversible by preserving the current state as a separate snapshot.
- Include all dimensions, player data, configs, mods/plugins/datapacks, and metadata according to a visible backup profile.
- Import/export worlds and server bundles with safe ZIP extraction and path traversal protection.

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
