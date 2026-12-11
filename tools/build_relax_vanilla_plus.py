#!/usr/bin/env python3
"""Build the RELAX Vanilla+ 26.3 Fabric server-friendly Modrinth pack."""
import json
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path

MC = "26.3"
LOADER = "fabric"
UA = "Katsuraz-RELAX-VanillaPlus/1.0 (GitHub Actions)"
API = "https://api.modrinth.com/v2"

# These are the exact files from the user's RELAX Prism instance.
# CurseForge file IDs and SHA-1 hashes are pinned to avoid silently replacing them.
CURSEFORGE_MODS = [
    {
        "filename": "vanilla_timber-2.2.10-26.3-fabric.jar",
        "project_id": 1709833,
        "file_id": 9787371,
        "sha1": "84d2a043b6054c1f71e6c8d2323d9bd15c249664",
        "size": 589517,
    },
    {
        "filename": "veinminer-2.1.5-26.3-fabric.jar",
        "project_id": 1709829,
        "file_id": 9788411,
        "sha1": "f22f0632b992bbbc178a4adda78147b6ffeaee1a",
        "size": 313958,
    },
]

# Additional lightweight server-side Vanilla+ mods, resolved for this exact MC/loader.
SEEDS = [
    "pneumono_gravestones",
    "waystones",
    "lithium",
    "ferrite-core",
    "fabric-api",
]

def get_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=45) as response:
        return json.loads(response.read().decode("utf-8"))

def versions_for(project):
    q = urllib.parse.urlencode({
        "loaders": json.dumps([LOADER]),
        "game_versions": json.dumps([MC]),
    })
    return get_json(f"{API}/project/{urllib.parse.quote(project, safe='')}/version?{q}")

def resolve_project(project):
    versions = versions_for(project)
    versions = [v for v in versions if v.get("version_type") == "release"]
    if not versions:
        raise RuntimeError(f"No stable Fabric {MC} release found for {project}")
    return versions[0]

resolved, queue = {}, list(SEEDS)
while queue:
    project = queue.pop(0)
    if project in resolved:
        continue
    version = resolve_project(project)
    resolved[project] = version
    for dep in version.get("dependencies") or []:
        if dep.get("dependency_type") != "required":
            continue
        if dep.get("version_id"):
            dep_version = get_json(f"{API}/version/{dep['version_id']}")
            pid = dep_version.get("project_id")
            if pid and pid not in resolved:
                resolved[pid] = dep_version
                for nested in dep_version.get("dependencies") or []:
                    if nested.get("dependency_type") == "required" and nested.get("project_id") and nested["project_id"] not in resolved:
                        queue.append(nested["project_id"])
        elif dep.get("project_id") and dep["project_id"] not in resolved:
            queue.append(dep["project_id"])

files, seen = [], set()
for mod in CURSEFORGE_MODS:
    path = "mods/" + mod["filename"]
    seen.add(path)
    files.append({
        "path": path,
        "hashes": {"sha1": mod["sha1"]},
        "env": {"client": "required", "server": "required"},
        "downloads": [
            f"https://www.curseforge.com/api/v1/mods/{mod['project_id']}/files/{mod['file_id']}/download"
        ],
        "fileSize": mod["size"],
    })
    print(f"Pinned exact RELAX mod: {mod['filename']}")

for project, version in resolved.items():
    env = version.get("environment") or {}
    if env.get("server") == "unsupported":
        print(f"Skipping client-only project {project}")
        continue
    primary = next((f for f in version.get("files", []) if f.get("primary")), None)
    if primary is None and version.get("files"):
        primary = version["files"][0]
    if not primary:
        raise RuntimeError(f"No downloadable file for {project} ({version.get('version_number')})")
    path = "mods/" + primary["filename"]
    if path in seen:
        continue
    seen.add(path)
    files.append({
        "path": path,
        "hashes": primary["hashes"],
        "env": {"client": env.get("client", "required"), "server": env.get("server", "required")},
        "downloads": [primary["url"]],
        "fileSize": primary["size"],
    })
    print(f"Included {project}: {version.get('version_number')}")

fabric_meta = get_json(f"https://meta.fabricmc.net/v2/versions/loader/{MC}")
stable_loader = next((v for v in fabric_meta if v.get("stable")), fabric_meta[0])
manifest = {
    "formatVersion": 1,
    "game": "minecraft",
    "versionId": "RELAX-VanillaPlus-26.3-v1",
    "name": "RELAX Vanilla+ 26.3",
    "summary": "Vanilla-friendly Fabric server pack using the exact Vanilla Timber and Veinminer mods from RELAX, plus lightweight quality-of-life and performance additions.",
    "files": files,
    "dependencies": {"minecraft": MC, "fabric-loader": stable_loader["version"]},
}
out = Path("dist")
out.mkdir(exist_ok=True)
pack = out / "RELAX-VanillaPlus-26.3.mrpack"
with zipfile.ZipFile(pack, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("modrinth.index.json", json.dumps(manifest, indent=2))
    z.writestr(
        "README.txt",
        "RELAX Vanilla+ 26.3\n"
        "Uses the exact RELAX mods Vanilla Timber 2.2.10 and Veinminer 2.1.5.\n"
        "Fabric server-friendly pack. Import this .mrpack in PocketCraft or a compatible Modrinth pack installer.\n"
        "No Geyser/Floodgate. Back up your world before installing mods.\n"
    )
print(f"Built {pack} with {len(files)} mod files.")
