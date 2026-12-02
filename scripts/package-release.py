"""Build both installation ZIPs from a release tag or a local preview tree."""

import argparse
from io import BytesIO
from pathlib import Path
import re
import subprocess
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


SKILL_NAME = "topic-selection"
SKILL_PATH = f"skills/{SKILL_NAME}/"
WORKBUDDY_FIELDS = b"agent_created: true\nuser-invocable: true\n"


def read_source(root, version, preview):
    if preview:
        paths = (root / SKILL_PATH).rglob("*")
        files = {
            path.relative_to(root).as_posix(): path.read_bytes()
            for path in paths
            if path.is_file()
        }
        files["LICENSE"] = (root / "LICENSE").read_bytes()
    else:
        archive = subprocess.check_output(
            ["git", "archive", "--format=zip", f"refs/tags/{version}", SKILL_PATH, "LICENSE"],
            cwd=root,
        )
        with ZipFile(BytesIO(archive)) as source:
            files = {item.filename: source.read(item) for item in source.infolist() if not item.is_dir()}

    license_text = files.pop("LICENSE")
    entries = {name.removeprefix(SKILL_PATH): data for name, data in files.items()}
    entries["LICENSE"] = license_text
    return entries


def workbuddy_manifest(manifest):
    if not manifest.startswith(b"---\n") or b"\n---\n" not in manifest[4:]:
        raise ValueError("SKILL.md must have LF-terminated YAML front matter")
    metadata, body = manifest[4:].split(b"\n---\n", 1)
    if re.search(rb"(?m)^(agent_created|user-invocable):", metadata):
        raise ValueError("The common manifest already contains WorkBuddy fields")
    return b"---\n" + metadata + b"\n" + WORKBUDDY_FIELDS + b"---\n" + body


def write_zip(path, entries):
    with ZipFile(path, "w", compression=ZIP_DEFLATED) as package:
        for name, contents in sorted(entries.items()):
            entry = ZipInfo(f"{SKILL_NAME}/{name}")
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            package.writestr(entry, contents, compress_type=ZIP_DEFLATED, compresslevel=9)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("version", help="Release tag, such as v1.2.0")
    parser.add_argument("output", type=Path, help="Directory for the two ZIPs")
    parser.add_argument("--preview", action="store_true", help="Use the working tree before tagging")
    args = parser.parse_args()
    if not re.fullmatch(r"v\d+\.\d+\.\d+", args.version):
        parser.error("version must have the form vX.Y.Z")

    root = Path(__file__).resolve().parents[1]
    common = read_source(root, args.version, args.preview)
    workbuddy = {**common, "SKILL.md": workbuddy_manifest(common["SKILL.md"])}
    args.output.mkdir(parents=True, exist_ok=True)
    write_zip(args.output / f"{SKILL_NAME}-{args.version}.zip", common)
    write_zip(args.output / f"{SKILL_NAME}-{args.version}-workbuddy.zip", workbuddy)


if __name__ == "__main__":
    main()
