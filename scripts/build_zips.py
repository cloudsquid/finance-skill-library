#!/usr/bin/env python3
"""Keep zips/<skill>.zip in step with skills/<skill>/.

The zips are what people upload to Claude.ai, so each one must hold the
skill folder at its top level: <skill>/SKILL.md, <skill>/references/...

    python3 scripts/build_zips.py           rebuild the zips that are out of date
    python3 scripts/build_zips.py --check   change nothing; exit 1 if any zip is out of date

A zip is rewritten only when its contents differ from the folder, so a
rebuild leaves the zips of untouched skills byte-for-byte as they were.
"""
from __future__ import annotations

import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
ZIPS = ROOT / "zips"
SKIP_NAMES = {".DS_Store"}
SKIP_DIRS = {"__pycache__", ".git"}
FIXED_TIME = (2026, 1, 1, 0, 0, 0)


def folder_contents(skill_dir: Path) -> dict[str, bytes]:
    files = {}
    for path in sorted(skill_dir.rglob("*")):
        rel = path.relative_to(skill_dir)
        if not path.is_file() or path.name in SKIP_NAMES or path.suffix == ".pyc":
            continue
        if SKIP_DIRS.intersection(rel.parts):
            continue
        files[f"{skill_dir.name}/{rel.as_posix()}"] = path.read_bytes()
    return files


def zip_contents(zip_path: Path) -> dict[str, bytes] | None:
    if not zip_path.exists():
        return None
    with zipfile.ZipFile(zip_path) as zf:
        return {n: zf.read(n) for n in zf.namelist() if not n.endswith("/")}


def write_zip(zip_path: Path, files: dict[str, bytes]) -> None:
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for name in sorted(files):
            info = zipfile.ZipInfo(name, date_time=FIXED_TIME)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = 3
            info.external_attr = 0o644 << 16
            zf.writestr(info, files[name])


def main() -> int:
    check_only = "--check" in sys.argv[1:]
    skills = sorted(p for p in SKILLS.iterdir() if (p / "SKILL.md").is_file())
    stale = [p.name for p in skills if zip_contents(ZIPS / f"{p.name}.zip") != folder_contents(p)]
    orphans = sorted(z.name for z in ZIPS.glob("*.zip") if z.stem not in {p.name for p in skills})

    if check_only:
        for name in stale:
            print(f"out of date: zips/{name}.zip")
        for name in orphans:
            print(f"no matching skill folder: zips/{name}")
        if stale or orphans:
            print("Run: python3 scripts/build_zips.py")
            return 1
        print(f"all {len(skills)} zips match their skill folders")
        return 0

    ZIPS.mkdir(exist_ok=True)
    for name in stale:
        write_zip(ZIPS / f"{name}.zip", folder_contents(SKILLS / name))
        print(f"rebuilt zips/{name}.zip")
    for name in orphans:
        (ZIPS / name).unlink()
        print(f"removed zips/{name}")
    print(f"{len(skills)} skills, {len(stale)} zips rebuilt, {len(orphans)} removed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
