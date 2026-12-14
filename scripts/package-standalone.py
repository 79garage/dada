"""Build the public ZIP and checksum from a fixed file list with no local binaries."""

import argparse
from hashlib import sha256
from pathlib import Path
import re
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

BASE = Path(__file__).resolve().parents[1]
FILES = ("SKILL.md", "references/local.md", "references/review.md", "references/setup.md", "scripts/setup.py", "scripts/lcs.py")


def build(directory):
    source = BASE / "standalone"
    files = {"dada/" + name: source / "dada" / name for name in FILES}
    files.update({"README.md": source / "README.md", "LICENSE": BASE / "LICENSE", "NOTICE": BASE / "NOTICE"})
    text = files["dada/SKILL.md"].read_text(encoding="utf-8")
    version = re.search(r'^  version: "(\d+\.\d+\.\d+)"$', text, flags=re.M).group(1)
    filename = "dada-" + version + ".zip"
    for guide in (BASE / "README.md", BASE / "README.th.md", source / "README.md"):
        if filename not in guide.read_text(encoding="utf-8"):
            raise SystemExit(f"Check the version in {guide.name}")
    directory.mkdir(parents=True, exist_ok=True)
    dest = directory / filename
    checksum = dest.with_suffix(".zip.sha256")
    if dest.exists() or checksum.exists():
        raise SystemExit("Use a new output folder.")
    with ZipFile(dest, "x") as archive:
        for name, path in sorted(files.items()):
            item = ZipInfo(name)
            item.create_system = 3
            item.external_attr = 0o100644 << 16
            archive.writestr(item, path.read_bytes().replace(b"\r\n", b"\n"), compress_type=ZIP_DEFLATED)
    digest = sha256(dest.read_bytes()).hexdigest()
    checksum.write_bytes(f"{digest}  {dest.name}\n".encode("ascii"))
    print(digest, dest.name)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("output", type=Path)
    build(cli.parse_args().output)
