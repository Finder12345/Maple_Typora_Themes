"""Build an offline installer for a single-file Typora theme."""

import argparse
from pathlib import Path
import re
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parents[1]
PREVIEWS = {
    "shika-ink": ("dark", "print", "icons", "links"),
    "tidebook": ("light", "dark", "icons"),
}


def contents(slug):
    theme = ROOT / "themes" / slug
    css = f"install/{slug}.css"
    header = (theme / css).read_text(encoding="utf-8").split("*/", 1)[0]
    version = re.search(r"\b(\d+(?:\.\d+)+)[ \t]*$", header, re.MULTILINE)
    if not version:
        raise ValueError(f"No version found in the header of {css}")
    name = f"{slug}-{version[1]}"
    files = (
        css,
        "Install-macOS.command",
        "Install-Windows.cmd",
        "README.md",
        "sample.md",
        *(f"previews/{image}.png" for image in PREVIEWS[slug]),
    )
    # Keep packaged files identical across macOS and Windows checkouts.
    payload = {path: (theme / path).read_bytes() for path in files}
    for path in ("LICENSE", "THIRD_PARTY_NOTICES.md"):
        payload[path] = (ROOT / path).read_bytes()
    for path in sorted((ROOT / "LICENSES").glob("*.txt")):
        payload[path.relative_to(ROOT).as_posix()] = path.read_bytes()
    for path, data in payload.items():
        if not path.endswith(".png"):
            data = data.replace(b"\r\n", b"\n")
            payload[path] = data.replace(b"\n", b"\r\n") if path.endswith(".cmd") else data
    return name, payload


def package(slug):
    name, payload = contents(slug)
    output = ROOT / "downloads" / f"{name}.zip"
    output.parent.mkdir(exist_ok=True)
    temp = output.with_suffix(".zip.tmp")
    with ZipFile(temp, "w") as archive:
        for path, data in payload.items():
            entry = ZipInfo(f"{name}/{path}")
            entry.create_system = 3
            entry.external_attr = (0o100755 if path.endswith(".command") else 0o100644) << 16
            archive.writestr(entry, data, compress_type=ZIP_DEFLATED)
    temp.replace(output)
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("theme", choices=PREVIEWS)
    print(package(parser.parse_args().theme))
