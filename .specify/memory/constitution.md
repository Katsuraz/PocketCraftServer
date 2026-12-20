# PocketCraft Constitution

## Product identity
PocketCraft is an original native Kotlin Android Minecraft server manager. Extend the existing application and repository; do not rewrite it as a demo or unrelated product.

## Core principles
1. **Protect player worlds first.** Any destructive world, file, mod, plugin, or update operation must be previewable, backed up, integrity-checked, and reversible.
2. **Truthful status.** Distinguish process-running, Minecraft-ready, Geyser-listening, tunnel-assigned, and externally-reachable states. Never infer one from another.
3. **Simple by default, advanced when needed.** Prefer guided flows and clear controls over requiring users to edit YAML or run shell commands.
4. **Android-native operation.** No Termux dependency. Respect Android lifecycle, foreground-service, storage, battery, thermal, memory, and native ABI constraints.
5. **Security and privacy.** Never log or expose passwords, Playit tokens, tunnel secrets, signing keys, or other credentials. Keep RCON disabled unless explicitly and securely configured.
6. **Compatibility before mutation.** Verify Minecraft, loader, Java runtime, server software, mod/plugin, Geyser, and Bedrock compatibility before applying changes.
7. **Original implementation.** Learn from public product capabilities, but do not copy proprietary source, branding, assets, or private APIs.
8. **Graceful capability disclosure.** Clearly label experimental, unsupported, provider-dependent, and unverified behavior.
9. **Automate safely.** Scheduled actions require limits, visible history, cancellation, and loop prevention.
10. **Accessibility and recoverability.** Provide readable touch-first UI, progress, useful errors, export paths, and recovery instructions.

## Required engineering practices
- Kotlin-first implementation consistent with existing project architecture.
- Use official or documented provider interfaces; pin and verify downloaded binaries where practical.
- Validate archives and extracted paths; prevent traversal and unsafe overwrites.
- Use explicit state machines for server lifecycle, updates, backups, and tunnels.
- Add unit tests for domain logic and failure paths; integration tests for file formats and provider boundaries.
- Do not mark a feature complete based solely on compilation or a process starting.
- Preserve existing data formats and provide migration/rollback for schema or storage changes.
- Document permissions, network exposure, data retention, and destructive-operation consequences.

## Planning and release rule
The project remains in planning/specification until the full agreed feature inventory is specified, architecturally integrated, and checked for conflicts. Do not create incremental APK releases or require repeated device tests during this phase. After the planned scope is integrated, run one consolidated CI/build and device/network validation campaign before release.

## Definition of done
A feature is done only when its user stories, acceptance criteria, error states, security implications, migration behavior, tests, documentation, and observable success signals are complete. Experimental features must remain explicitly labeled until validated on supported real devices and networks.
