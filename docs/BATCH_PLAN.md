# PocketCraft Batch Plan

Status: planning/specification only. No app implementation, APK builds, or device-testing cycles until every batch below has a complete specification and the integrated plan passes review.

## Working rule: one "next" = one batch

When the user says **next**, complete exactly the next numbered batch in this plan. A batch is a meaningful, dependency-aware unit of planning work, not one tiny task. Finish its research, source audit, decisions, spec updates, acceptance criteria, and project-state updates before moving on. Do not silently skip ahead or start implementation.

Keep updates efficient:
- Reuse shared architecture and decisions instead of writing duplicate specifications.
- Audit the existing code once, in a structured pass, and cite concrete file/class/function evidence in the implementation matrix.
- Group features that share data models, lifecycle hooks, storage, or UI surfaces.
- Prefer one shared engine with focused adapters over separate implementations.
- Record unresolved decisions explicitly; do not block an entire batch for optional polish.
- Update only the relevant documents and the central project state; avoid repeated README churn.
- Do not build APKs or ask for repeated phone tests during planning.

## Batch sequence

### Batch 1 — Baseline source audit and planning foundation
**Purpose:** establish what PocketCraft actually has before designing additions.

- Inspect repository tree, app modules, architecture, persistence, server process lifecycle, file operations, backup/export/import, add-on management, logs, Playit/Geyser, CI and tests.
- Map each roadmap capability to: implemented and evidenced, partial/experimental, absent, or blocked/unsupported.
- Identify reusable components and technical constraints, especially Android storage/background limits and low-memory behavior.
- Create a concise implementation-gap matrix and shared domain model glossary.
- No speculative claims based only on README text.

**Exit gate:** every major workstream has source-backed baseline status, reusable components, and known blockers.

### Batch 2 — Shared safety, storage and operation foundation
**Purpose:** define common foundations once so later features do not reinvent them.

- Unified operation/job model: queued, validating, waiting for server stop, running, verifying, completed, failed, cancelled, rollback available.
- Shared progress, cancellation, notifications, audit history and recoverable error model.
- File-operation safety: path confinement, atomic staging/replacement, checksums, free-space preflight, symlink/archive protections and crash recovery.
- Server/world lock and external-modification detection.
- Confirmation policy for destructive actions; no destructive automation without explicit user confirmation.
- Android lifecycle, foreground-service, battery, thermal, memory and scoped-storage boundaries.

**Exit gate:** one reusable safety/operation architecture can support backup, restore, updates, cleanup, world editing and recovery.

### Batch 3 — Backup, restore, backup health and storage manager
**Purpose:** complete all backup-related design together.

- Finish `BACKUP_RESTORE_SPEC.md`, including full-server/world profiles and Mods Only, Datapacks Only, or Mods + Datapacks backups that exclude world/player/dimension data.
- Add backup health checker: manifest/checksum verification, incomplete/corrupt status, restore-readiness indicator and periodic/manual verification.
- Add storage manager: usage by worlds/dimensions, backups, add-ons, logs, caches, temporary files and app/runtime data.
- Safe cleanup suggestions with exact path, size, age and impact preview; never automatically delete worlds or the only verified backup.
- Retention, pinned backups, low-space warnings, local and optional user-owned Drive transfers.
- Restore preview, staging, verification, reversible swap and undo.

**Exit gate:** all backup/restore/storage flows share the Batch 2 foundation and have explicit data-inclusion/exclusion and failure-recovery tests.

### Batch 4 — Add-on profiles and compatibility center
**Purpose:** unify mod/datapack management and avoid repeated dependency logic.

- Named mod/datapack profiles, profile duplication, comparison, activation and rollback.
- Reuse one dependency resolver for install, update, profile switching and restore.
- Compatibility checks for Minecraft version, server software/loader, dependency versions, client-only/server-only status and known conflicts.
- Batch update preview, update pinning, changelog/version diff, staged apply and rollback.
- Preserve configs where appropriate; never silently replace files or apply an incompatible profile.
- Import/export profiles independently of worlds.

**Exit gate:** profile changes and bulk add-on operations are previewable, reversible, and covered by compatibility acceptance cases.

### Batch 5 — Server recovery center and activity history
**Purpose:** make failures diagnosable and recovery safe.

- Crash/startup failure detection, log grouping and plain-language diagnosis with evidence and confidence.
- Correlate recent changes (mod installs, config edits, updates, world operations) with failure time.
- Safe suggested actions: inspect logs, disable a recently added add-on, restore prior config/profile, restore backup.
- Activity timeline for starts/stops/crashes/updates/restores/config changes/cleanup and user-initiated actions.
- Optional bounded auto-restart only after explicit opt-in, with cooldown, exponential backoff, restart cap and crash-loop detection.
- No automatic destructive fixes; every repair previews impact and asks for confirmation.

**Exit gate:** recovery recommendations are traceable to logs/events and all repair actions are reversible or explicitly marked otherwise.

### Batch 6 — World protection, map and maintenance
**Purpose:** specify world-facing operations after backup and locking foundations exist.

- World protection before delete/replace/import/regeneration.
- World and dimension discovery, external modification detection and safe server-stop enforcement.
- Chunk/region map, selection, protected areas, dry-run impact list and storage/time estimates.
- Regeneration boundaries, cross-chunk structure warnings, modded-dimension detection and rollback.
- Preserve player data, advancements, stats, containers, entities and POI by clear chunk-level rules.
- World integrity checks and operation history.

**Exit gate:** every world mutation has a dry-run, verified snapshot, stopped-server gate, post-check and rollback path.

### Batch 7 — Server presets, lifecycle and administration
**Purpose:** group common server setup and operational UX.

- Server presets for Vanilla, Fabric, Paper and other supported platforms; presets are capability-aware and do not promise unsupported runtimes.
- Guided setup, templates, server duplication and safe configuration profiles.
- Lifecycle states and startup/stall detection; graceful stop, stop-while-starting and warned forced-stop fallback.
- Player directory, whitelist/operators, moderation, join/leave events and player-aware notifications.
- Console/log improvements, settings editors, file manager safeguards, server metrics and performance history.
- Clearly distinguish measurable metrics from estimates or unavailable data.

**Exit gate:** presets and administration flows reuse lifecycle, compatibility, operation and history foundations.

### Batch 8 — Playit, Geyser and cross-play reliability
**Purpose:** consolidate networking work after server lifecycle states are defined.

- Agent presence, executable, claim/authentication, process, tunnel assignment and local listener states.
- Separate Java readiness, Geyser listener readiness, tunnel mapping and externally verified reachability.
- Play Together guided setup, Java/Bedrock endpoint handling, QR/share cards and troubleshooting.
- Supported provider API boundaries, no invented tunnel allocation guarantees, credential redaction and secure storage.
- Tunnel reconnect/backoff, address lifecycle, explicit public exposure consent and whitelist warning.
- LAN vs internet instructions and network test limitations.

**Exit gate:** no address is labelled joinable without the appropriate verified signals; provider limitations are visible.

### Batch 9 — Automation, remote access and quick controls
**Purpose:** design background and remote features on top of the shared job/lifecycle model.

- Scheduled backups, saves, restarts, announcements and commands.
- Sleep-when-empty/wake-on-join only where Android and network constraints support it.
- Health checks and bounded recovery automation with no restart loops.
- Authenticated remote dashboard/device pairing, trusted devices, least privilege and audit trail.
- Widgets, Quick Settings tile, app shortcuts and notifications subject to Android restrictions.
- Quiet hours and per-server controls.

**Exit gate:** automation is opt-in, observable, bounded, and cannot bypass safety confirmations.

### Batch 10 — Navigation, interaction design and visual system
**Purpose:** design the app's complete experience as one coherent product, rather than styling screens independently after implementation.

- Audit the current screens, navigation paths, components, themes and interaction patterns; preserve familiar working flows unless there is a clear usability reason to change them.
- Define the information architecture: primary destinations, per-server workspace, global actions, settings, file access and contextual sub-pages.
- Design key user journeys end-to-end: create/select server, start/stop, Play Together, install/manage add-ons, inspect players/console, backup/restore, recover from failure and maintain worlds.
- Establish a consistent visual design system: color tokens, typography, spacing, shape, elevation, iconography, status colors, motion and reusable components. Retain PocketCraft's existing Woodland and Midnight identity as supported themes, refining consistency rather than replacing them without reason.
- **Visual direction: minimalistic, calm and task-first.** Use generous but efficient spacing, restrained colors, clear typography, simple icons and low-noise surfaces. Keep only the most important server status and primary actions prominent; move infrequent/advanced controls into clearly named contextual sections. Avoid cluttered dashboards, decorative cards, excessive borders, gradients, blur and needless animation.
- **Navigation direction: obvious and shallow.** Keep a small number of stable primary destinations, make the selected server/context unmistakable, use consistent labels and predictable back behavior, and avoid deeply nested menus or duplicate routes. Common actions (start/stop, Play Together, console, add-ons, backup) should be reachable quickly from the server workspace. Prefer progressive disclosure: simple defaults first, advanced settings only when requested.
- Every screen must answer three questions at a glance: where am I, which server am I managing, and what can I safely do next. Show status with concise text plus accessible visual indicators; never rely on color alone.
- Specify screen layouts and states for phone-first use, including loading, empty, offline, error, permission denied, progress, success, warning and destructive confirmation.
- Define navigation behavior: back handling, deep links, search/filter, persistent server context, bottom/top navigation choice, overflow actions and prevention of confusing navigation dead ends.
- Define interaction feel: responsive feedback, touch targets, gestures only where discoverable, animations that remain lightweight, haptics/sounds with controls, and reduced-motion behavior.
- Create low-fidelity wireframes or screen-by-screen layout specs for the highest-traffic flows before detailed visual polish. Reuse one shared component library and avoid one-off screen patterns.
- Include accessibility and localization requirements from the start: scalable text, contrast, screen-reader labels, keyboard/focus behavior, and Filipino-ready strings without hard-coded UI text.
- Keep dashboards information-dense but readable on low-resolution phones; avoid expensive visual effects that hurt performance on modest devices.

**Exit gate:** navigation map, key-flow wireframes, reusable design tokens/components, screen/state inventory and interaction rules are reviewed before implementation.

### Batch 11 — UX quality, accessibility, localization and feature parity closure
**Purpose:** validate the experience across the complete feature set and close parity decisions.

- Onboarding, setup checklist, contextual help, plain-language status and troubleshooting.
- Filipino localization support, accessibility, tablet layouts and concise recovery guidance.
- Themes, server cards, invite/QR/MOTD/icon polish and optional dashboard presentation, consistent with Batch 10's design system.
- Complete Anvil-MC parity matrix review; mark each item supported, intentionally unsupported, blocked, or deferred with evidence.
- Reconcile roadmap, README, project state, Spec Kit constitution and all feature specs.

**Exit gate:** no unclassified parity items or contradictory requirements remain; every accepted feature has an owner spec and acceptance criteria.

### Batch 12 — Integrated architecture review and implementation-ready spec
**Purpose:** one final planning gate before any implementation begins.

- Run Spec Kit clarify/analyze/checklist workflow across all specs, architecture, tasks and acceptance criteria.
- Resolve duplicate systems, data-model mismatches, dependency cycles, privacy/security gaps and Android lifecycle conflicts.
- Produce one dependency-ordered implementation plan and one consolidated verification matrix.
- Identify tests that can run in CI/emulators and the small set requiring the physical phone or separate network.
- Define one consolidated build/test campaign with grouped scenarios, test data, rollback and time budget.

**Exit gate:** complete scope is internally consistent, implementation tasks are ordered, and the user explicitly approves leaving planning mode.

## After all planning batches

Only after Batch 12 passes and the user approves:

1. Implement in dependency order, keeping changes grouped into coherent commits/PRs. Do not publish test APKs or interrupt the user for routine incremental device checks.
2. Run unit, static, integration and CI checks continuously where they do not require the user's phone.
3. Perform **one consolidated device-validation campaign** after the integrated feature set is ready. Group scenarios to avoid reinstalling or resetting the app repeatedly.
4. Fix issues found by that campaign, then run focused regression checks only for affected areas.
5. Prepare release only after backup/restore, signing, world safety, add-on compatibility and Java/Bedrock networking gates pass.

## Explicit scope decisions

- Phone-to-phone migration is out of scope. Reliable backups and restore are sufficient.
- Add-on-only backups are in scope and must never silently include world/player/dimension data.
- No automatic deletion, world mutation, mod replacement, restore or repair without preview and explicit confirmation.
- No incremental APK build or repeated device testing during planning.
- A user message of **next** advances exactly one batch; report what was completed, update repository documents, and state the next batch number.
