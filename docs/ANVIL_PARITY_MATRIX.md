# Anvil-MC Capability Audit — PocketCraft Parity Matrix

Research snapshot: 2026-12-21  
Primary source: https://anvil-mc.com/changelog (47 releases listed; latest listed v2.3.8, Dec 16, 2026)  
Secondary sources:
- https://anvil-mc.com/minecraft-server-app-android
- https://anvil-mc.com/blog/server-automation-sleep-when-empty
- https://anvil-mc.com/blog/anvil-mc-rebrand
- https://play.google.com/store/apps/details?id=com.armmc.app

This is a product-capability comparison, not an instruction to copy Anvil-MC's code, branding, assets, private infrastructure, or paid business model. "PocketCraft baseline" is based on the current repository README and must be verified against source code before implementation. "Existing (verify)" means documentation claims a feature exists but does not prove current device behavior.

| Anvil-MC capability | Upstream evidence | PocketCraft baseline | Planned PocketCraft improvement |
|---|---|---|---|
| Guided server setup and smart defaults | v1.5.2, v2.0.4, product overview | Existing (verify) | Unified quick/full setup, smart defaults, advanced path, resumable setup checklist |
| Server software/version picker | v1.5.6, v2.3.6 | Partial: Fabric-first launcher and version entry | Capability matrix for Vanilla/Fabric/Quilt/Forge/NeoForge/Paper/Spigot/Purpur/custom JAR, runtime and protocol filtering |
| Game-mode templates | v1.6.5 | Not documented | Survival/Creative/Superflat/Amplified and maintained SkyBlock/OneBlock/AcidIsland/CaveBlock templates |
| Mod/plugin/datapack browser | v1.4.1, v1.8.6, v2.3.2 | Partial: Modrinth/modpack and mod management | Categories, sorting, pagination, authors/icons/download stats, queue before creation |
| Modpack imports | v1.7.6, v2.0.5 | Existing (verify): mrpack and CurseForge ZIP import | Forge/NeoForge support, dependency graph, integrity, dry-run, migration and rollback |
| Dependency handling | v1.8.6, v2.3.2 | Partial | Required/optional/incompatible/circular dependency resolver; bulk repair and disabled-required detection |
| Version migration with add-ons | v1.9.2, v2.3.2 | Not documented as complete | Preflight compatibility report, update matching builds, disable incompatible mods without deleting, pin and rollback |
| Geyser/Bedrock crossplay | v1.5.3, v2.0.7, v2.2.6, v2.3.8 | Existing experimental | Protocol-aware Geyser/Floodgate/NetherNet matrix, Bedrock identity whitelist, external join tests |
| Tunnel automation | v1.5.0, v1.5.3, v2.0.7 | Existing experimental embedded Playit agent and Play Together | Versioned agent adapter, guided claim, safe tunnel setup, reconnect, truthful endpoint validation |
| Live console and logs | v1.9.7 | Existing | Search/filter/history/autocomplete, log rotation, structured events, safe export and crash context |
| Startup progress and stalled detection | v2.0.1, v2.2.4 | Partial: readiness detection | Startup stages, progress estimates, cancellable startup, stalled-state recovery, shutdown progress |
| Crash analysis and quick fixes | v1.6.2, v1.8.9, v2.2.7 | Partial: diagnostic logging | Local parser, optional privacy-safe AI analysis, reversible quick fixes, crash-loop protection |
| Player management | v1.7.7 | Not fully documented | Online/history/whitelist/admin/ban views, stats, XUID/UUID mapping, join requests and moderation audit |
| World map | v1.7.7 | Not documented | Dimension-aware map, chunk selection/protection and selective regeneration |
| Performance mode and benchmark | v1.7.4, v1.9.5, v1.9.7 | Not documented | Android-aware profiles, benchmark, TPS/MSPT/CPU/RAM/temp history and recommendations |
| World backups and restore | v1.6.2, v1.4.2, v2.0.2, v2.0.3 | Existing ZIP import/export (verify) | Manual, stop/sleep and scheduled backups; local + optional user-owned Drive; resumable Wi-Fi-only uploads; retention/pinning; restore to same/other/new server with verified pre-restore snapshot and undo; all dimensions; versioned SHA-256 manifest; safe staging; separate Mods-only, Datapacks-only or combined backup without world/player/dimension data. Phone-to-phone migration is out of scope. Detailed spec: BACKUP_RESTORE_SPEC.md |
| Phone-to-phone transfer | v2.2.8 | Not documented | Paired direct transfer, resumable, encrypted/authenticated session, checksums and storage preflight |
| File manager and undo | v2.0.3 | Partial: Android Files provider and ZIP export | Multi-select, move/copy between servers, search/sort, undo trash, archive preview and remote file manager |
| Storage analytics and cleanup | v2.2.7 | Not documented | Per-server/global storage breakdown, safe cleanup suggestions and protected paths |
| Automation and sleep/wake | v1.9.1, v2.0.1 | Not documented | Scheduled commands/restarts/backups, player-aware sleep/wake where network wake is feasible, bounded crash restart |
| Remote dashboard | v1.4.5, v2.1.3, v2.1.6 | Not documented | Secure browser console/files/metrics/lifecycle, trusted devices, role-based shared access and audit |
| Widgets and shortcuts | v2.2.4 | Not documented | Android widget, Quick Settings tile and app shortcuts with permission/lifecycle-safe actions |
| Join/share cards and QR | v1.8.9, v2.2.4 | Partial: copy addresses | Share image, Java/Bedrock invite guide, Bedrock QR only after endpoint verification |
| Notifications and join requests | v2.2.7, v2.2.4 | Partial | Per-server player notifications, whitelist join-request approval, crash and automation notifications |
| Settings/MOTD editor | v2.0.4 | Existing server.properties editor | Validated multi-format editors, change-only save, unsaved-edit protection, live MOTD preview |
| Localization/help/feedback | v1.5.7, v1.6.1, v2.0.7 | Not documented | Filipino and English first, guided tour, changelog, diagnostics consent, in-app feedback |
| App update and signing | v1.4.5 | Existing signed-release updater (verify) | Stable signing, staged install, integrity, rollback/recovery and safe migration |
| Server duplication and clone | v2.2.7 | Not documented | Clone settings/content/world independently with explicit choices and unique identity |
| World pre-generation estimates | v2.3.6 | Not documented | Disk/time estimate, progress, cancellation, dimension/radius selection |

## Audit notes and limitations

- The upstream changelog changes. Recheck it before each major PocketCraft planning milestone and record the reviewed release/date.
- Anvil-MC's Google Play listing and product pages may describe capabilities or commercial tiers differently from the changelog. Verify actual availability and plan restrictions before treating a feature as free or unlimited.
- Anvil-MC's proprietary backend, tunnel allocation infrastructure, DDoS protection, custom domains, subscriptions and private APIs are not assumed reproducible. PocketCraft should use documented public interfaces or its own original infrastructure.
- Some Anvil-MC features are unsuitable for a phone-hosted app unless Android permits the required background work. Every automation feature needs Doze/OEM-kill, battery, thermal and process-death handling.
- Current PocketCraft documentation says the app is experimental and some Playit/Geyser/NetherNet behaviors remain unverified. A code audit and consolidated device/network test are required before marking parity achieved.
- Feature parity is not the product goal by itself. PocketCraft should improve safety, exportability, offline-first use, clarity, privacy, and reversible operations.
