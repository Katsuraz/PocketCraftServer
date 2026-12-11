# RELAX Vanilla+ 26.3

A lightweight, vanilla-friendly Fabric server modpack for Minecraft Java 26.3.

## Included features

- **Vein n' Timber**: combines tree felling (Timber-style) and vein mining in one mod. It supports server-side operation; optional client installation adds visual feedback.
- **Gravestones**: recover inventory after death.
- **Waystones**: craftable travel points for multiplayer exploration.
- **Lithium + FerriteCore**: server performance and memory optimizations.
- **Fabric API**: required mod library.

Geyser and Floodgate are intentionally excluded.

## Build

GitHub → Actions → **Build RELAX Vanilla+ Modpack** → Run workflow. Download the `RELAX-VanillaPlus-26.3` artifact from the completed run.

The workflow resolves current stable Modrinth releases compatible with Minecraft 26.3 + Fabric, includes required dependencies, and packages a standard `.mrpack`.

## Install

In PocketCraft, stop the server, back up the world, then import the generated `.mrpack` from the Mods/Modpack area. Restart and inspect the console. For Java clients, install the optional client-side parts of mods that request them if you want their extra client effects.

This pack is server-focused, not a complete client profile. Keep RELAX's graphics/audio mods (Sodium, VCraft, Kangetsu, etc.) on the PC client only unless a mod's page explicitly says it is required on both sides.

## Safety

This pack does not automatically migrate or replace worlds. Back up the existing world and configs before importing. All mod downloads are resolved from Modrinth at build time.
