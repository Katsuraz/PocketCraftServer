# PocketCraft Backup & Restore Specification

Status: planning/specification only. No implementation or APK build is authorized until the complete expansion scope is integrated and approved.

Research reviewed: 2026-12-21  
Reference implementation: Anvil-MC public backup overview and changelog  
- https://anvil-mc.com/
- https://anvil-mc.com/changelog
- https://anvil-mc.com/privacy-policy

## 1. Product goal

Give every PocketCraft server a dependable backup system that protects worlds and server configuration against corruption, accidental edits, failed updates, and destructive maintenance. Backups must be usable without a cloud account; cloud storage is an optional destination, not a requirement.

## 2. Backup destinations

### 2.1 Local device
- Save archives in an app-managed backup directory with an optional user-selected SAF destination.
- Show backup size, free space, last successful backup, and estimated space required before starting.
- Support manual backup, scheduled backup, and automatic backup on clean server stop or sleep.
- Keep local backups available offline and make them exportable/shareable.

### 2.2 Google Drive (optional)
- Connect only after explicit user consent through Google's supported OAuth flow.
- Upload directly from the device to the user's Drive; do not proxy world data through PocketCraft servers.
- Request the narrowest supported Drive scope (prefer app-created files / drive.file) and explain what files the app can access.
- Store OAuth credentials using Android Keystore-backed protection; never log tokens.
- Support Wi-Fi-only uploads, pause/resume, retry with backoff, quota and account error reporting, and disconnect/revoke guidance.
- Drive is one provider adapter, not a hard dependency. Design an interface for future user-selected storage providers without promising unsupported integrations.

## 3. Backup triggers and automation

- Back up now: one-tap manual action from the server overview and World/Backups page.
- On stop: create a backup after a clean server shutdown and process exit.
- On sleep: create a backup before the app enters its configured idle/sleep state, if storage and battery policy allow.
- Schedule: interval-based and daily schedules; allow schedules while players are online.
- Before risky actions: mandatory verified snapshot before restore, world regeneration, server/software migration, bulk add-on update, and other destructive maintenance.
- Per-server enable/disable, next-run display, last-run status, notification controls, and automation history.
- Missed schedules after Android process death or Doze must be reported and safely resumed; never imply a backup ran when it did not.
- Do not run overlapping backups for the same server. Queue or coalesce triggers.

## 4. Consistency while the server is running

- Prefer a server-aware snapshot protocol. For supported Java servers, issue save-off, then save-all flush, capture the world data, and always issue save-on in a finally-style recovery path.
- Verify the save command response and server capability before claiming a live consistent snapshot.
- If the server does not support a safe live snapshot, offer a clean-stop backup instead; explain downtime before proceeding.
- Keep the freeze window as short as possible. For very large worlds, consider a staging snapshot or filesystem-level copy only when Android/storage semantics make it safe.
- Record server running state and snapshot method in the manifest.
- If the process dies or backup is interrupted, ensure saving is re-enabled on next startup and mark the partial archive invalid.

## 5. Backup profiles and contents

Provide clear profiles, with a visible inclusion manifest:
- World backup: active world, all detected dimensions (Overworld, Nether, End, and supported modded dimensions), level metadata, player data, advancements, stats, region/entity/POI data, datapacks and world-level configuration.
- Server backup: world backup plus server.properties, allow/deny/whitelist/operator lists, supported configuration files, startup configuration, and server metadata.
- Full server backup: server backup plus a manifest of Minecraft/server software version, Java requirement, loader, installed add-ons and exact versions, checksums, and restore instructions. Include add-on binaries only when licensing and source terms permit; otherwise record exact source/version/hash for reacquisition.
- **Mods & datapacks only (no world):** back up the server's mods directory, datapacks, and optionally related mod configuration files, without including any world folder, dimension data, player data, level metadata, or world progress. Let users choose Mods only, Datapacks only, or both. Include exact versions, loader/Minecraft compatibility, dependency metadata, source URLs and SHA-256 hashes in the manifest. For datapacks stored inside a world's datapacks folder, extract and package the datapack files without packaging the containing world. During restore, let users select a target server and, for world-scoped datapacks, a target world; never overwrite unrelated files silently. Warn about missing/incompatible dependencies and offer a preview before applying.
- Never include credentials, Playit claim tokens, OAuth tokens, private keys, signing keystores, or unrelated app-private data. Redact secrets from configuration exports and explicitly list excluded files.
- Detect unknown dimensions, symlinks, inaccessible paths, and unsupported file types; report omissions rather than silently skipping them.

## 6. Archive format and integrity

- Use a versioned archive format with a machine-readable manifest, stable relative paths, file sizes, timestamps, and SHA-256 checksums.
- Protect against path traversal, absolute paths, symlink escapes, duplicate paths, zip bombs, malformed archives, and decompression exhaustion.
- Stream large files; do not load an entire world/archive into RAM.
- Write to a temporary partial target, flush and verify, then atomically mark/publish as complete.
- Verify archive readability and manifest/checksums before it appears as a restorable backup.
- Support cancellation and safe cleanup of incomplete temporary files.
- Show progress by phase: preparing, snapshotting, compressing, verifying, uploading, complete/failed.

## 7. Retention and storage controls

- Per-server retention policy with configurable count and optional age/space ceiling.
- Never delete the newest known-good backup until a newer backup has completed and verified.
- Never delete user-created pinned backups automatically.
- Show which backups are protected, which will be removed, and reclaimed space before applying a policy change.
- Detect insufficient local space and cloud quota before work begins where possible.
- Optional Wi-Fi-only and charging-only controls; user can override for a one-time run.
- Provide rename, pin, export/share, delete, and metadata/details actions.

## 8. Restore workflows

- Restore to the same server, a different existing server, or a newly created server.
- Restore a backup as the active world while keeping the previous world in a separate timestamped rollback folder.
- Before every restore, create and verify a safety snapshot of the destination's current state. If that fails, block restore unless the user explicitly exports the current data and retries.
- Stop the destination server and verify process exit before replacing files.
- Preview target server, world name, included dimensions, software/add-on compatibility, estimated disk space, and files that will be replaced.
- Restore into staging, validate manifest and paths, then swap into place; never unpack directly over the only live world.
- Offer one-tap undo using the preserved pre-restore snapshot.
- For cross-version or cross-loader restores, show warnings and do not silently migrate formats.
- After restore, verify expected files/dimensions and provide a concise result report.

## 9. Add-on-only backup and restore

- Add a dedicated backup type that excludes the world entirely: no region files, dimensions, player data, level.dat, advancements, stats, or world progress.
- Support separate selection for mods, datapacks, and optional related configuration files.
- Detect global/server datapack locations and world-scoped datapack locations. For world-scoped datapacks, package only the selected datapack directory contents and retain metadata describing the original world association.
- Restore mods into a selected server's mods directory and datapacks into either the server datapacks directory (where supported) or a user-selected world's datapacks directory.
- Preview files, conflicts, dependencies, loader/version compatibility, and destination before applying. Preserve existing files and provide a reversible restore snapshot.
- Do not silently include world data just because a datapack resides inside a world folder.

## 10. UI and information architecture

- Dedicated Backups section per server, plus a global backup overview.
- Actions: Back up now, Restore, Schedule, Retention, Storage destination, Export, Rename, Pin, Delete.
- Each backup card shows timestamp, size, profile, destination, status, server/world identity, dimensions, and verification state.
- Automation tab shows backup schedule and last/next run.
- Notifications distinguish completed, failed, paused, waiting for Wi-Fi, insufficient storage, and restore requiring attention.
- Plain-language errors include a recovery action and never expose secrets.

## 11. Acceptance criteria

1. Manual local backup and restore round-trip a test server with Overworld, Nether, End, player data, configs, and datapacks intact.
2. Modded dimensions are detected and included or explicitly reported as unsupported.
3. Live backup cannot claim consistency unless the server-aware save sequence succeeds; fallback clean-stop flow works.
4. Stop/sleep/scheduled triggers do not overlap and are recorded accurately across process death and Doze.
5. Interrupted local archive creation and cloud upload resume or fail safely without presenting partial data as valid.
6. SHA-256 verification detects a deliberately modified archive/file.
7. Restore preserves the pre-restore destination and supports undo.
8. Malicious ZIP fixtures (path traversal, absolute paths, duplicate paths, symlinks, oversized expansion) are rejected safely.
9. Retention never deletes the only verified backup or pinned backups.
10. Low-storage, cloud quota, revoked permission, offline network, Wi-Fi-only, and cancellation cases produce actionable states.
11. Backup/export excludes credentials and signing material; automated tests assert secret redaction.
12. Large-world backup/restore is streamed and stays within a documented memory budget on low-RAM Android devices.
13. A Mods & Datapacks Only backup contains the selected add-ons and optional configs but no world/player/dimension files; tests inspect archive contents to prove this.
14. Add-on-only restore targets the correct server/world, previews conflicts and dependencies, and preserves existing files for undo.

## 12. Open architecture decisions for the planning phase

- Choose archive container and compression strategy based on streaming, random access, recovery, and CPU/battery trade-offs.
- Determine which server implementations support reliable live save/freeze semantics; default unknown implementations to clean-stop backup.
- Confirm Google Drive API scope, quota behavior, resumable upload protocol, and Android OAuth library versions before implementation.
- Define compatibility behavior for existing PocketCraft ZIP exports and backups.
- Define safe scheduling under Android WorkManager/foreground-service and OEM battery restrictions.
- Decide whether world-only is default or full-server bundle is default; UI must always show exact contents.

## 13. Source-derived feature parity

Anvil-MC publicly documents manual backups, Google Drive backups, backups on stop/sleep, scheduled backups while the server is running, restore to the same/another/new server, a pre-restore safety backup, configurable latest-backup retention, Wi-Fi-only uploads, resumable uploads, and rename/restore/delete. PocketCraft will not include phone-to-phone migration in this scope. It will add an explicit Mods & Datapacks Only profile that excludes all world data. These are product requirements, not claims about current PocketCraft implementation.
