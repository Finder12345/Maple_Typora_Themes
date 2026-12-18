"""Build a single-file Typora theme's offline installer from its repository copy."""

import argparse
from pathlib import Path
import re
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parents[1]
PREVIEWS = {
    "shika-ink": ("dark", "print", "icons"),
    "tidebook": ("light", "dark", "icons"),
}


def package(slug):
    theme = ROOT / "themes" / slug
    css = f"install/{slug}.css"
    header = (theme / css).read_text(encoding="utf-8").split("*/", 1)[0]
    version = re.search(r"\b(\d+(?:\.\d+)+)[ \t]*$", header, re.MULTILINE)
    if not version:
        raise ValueError(f"No version found in the header of {css}")
    name = f"{slug}-{version[1]}"
    output = ROOT / "downloads" / f"{name}.zip"
    output.parent.mkdir(exist_ok=True)
    files = (
        css,
        "Install-macOS.command",
        "Install-Windows.cmd",
        "README.md",
        "sample.md",
        *(f"previews/{image}.png" for image in PREVIEWS[slug]),
    )

    # Keep packaged files identical across macOS and Windows checkouts.
    temp = output.with_suffix(".zip.tmp")
    with ZipFile(temp, "w") as archive:
        for path in files:
            data = (theme / path).read_bytes()
            if not path.endswith(".png"):
                data = data.replace(b"\r\n", b"\n")
            if path.endswith(".cmd"):
                data = data.replace(b"\n", b"\r\n")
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
