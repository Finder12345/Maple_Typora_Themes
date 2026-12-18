"""Validate documentation, offline packages and installs in a temporary home."""

import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET
from zipfile import ZipFile

from package_theme import PREVIEWS, ROOT, contents


def check_links():
    ET.parse(ROOT / "docs/assets/maple.svg")
    docs = [ROOT / name for name in ("README.md", "THIRD_PARTY_NOTICES.md", "CONTRIBUTING.md")]
    for folder in ("themes", "docs"):
        docs.extend((ROOT / folder).rglob("*.md"))
    for path in docs:
        source = path.read_text(encoding="utf-8")
        prose = re.sub(r"```.*?```|<!--.*?-->", "", source, flags=re.S)
        links = re.findall(r'\]\(([^)]+)\)|(?:src|href|srcset)="([^"]+)"', prose)
        for markdown, html in links:
            url = urlsplit(markdown or html)
            if not url.scheme and not url.netloc and url.path:
                target = path.parent / unquote(url.path)
                if not target.exists():
                    raise ValueError(f"{path}: missing {url.path}")
    print(f"Checked {len(docs)} documents and banner")


def check_package(slug, work):
    name, payload = contents(slug)
    css = payload[f"install/{slug}.css"].decode("utf-8")
    if re.search(r"@import\b", css, re.I):
        raise ValueError(f"{slug}: unexpected import in single-file theme")
    urls = re.findall(r"""url\(\s*(['"])(.*?)\1\s*\)""", css, re.I | re.S)
    if len(urls) != len(re.findall(r"\burl\(", css, re.I)):
        raise ValueError(f"{slug}: check unquoted or malformed CSS URLs")
    for _, url in urls:
        if not url.startswith("data:image/svg+xml,"):
            raise ValueError(f"{slug}: unexpected resource {url[:64]}")
        ET.fromstring(unquote(url.split(",", 1)[1]))
    with ZipFile(ROOT / "downloads" / f"{name}.zip") as archive:
        expected = [f"{name}/{path}" for path in payload]
        if sorted(archive.namelist()) != sorted(expected):
            raise ValueError(f"{name}: ZIP file list does not match package sources")
        for path, data in payload.items():
            entry = archive.getinfo(f"{name}/{path}")
            if archive.read(entry) != data:
                raise ValueError(f"{name}: stale ZIP entry {path}, rebuild the package")
            if path.endswith(".command") and not (entry.external_attr >> 16) & 0o100:
                raise ValueError(f"{name}: missing macOS executable permission")
        archive.extractall(work)
    print(f"{name}: {len(urls)} SVGs and {len(payload)} files verified")
    return work / name


def check_install(slug, package, work):
    env = os.environ.copy()
    if sys.platform == "darwin":
        env["HOME"] = str(work)
        themes = work / "Library/Application Support/abnerworks.Typora/themes"
        command = ["/bin/bash", "Install-macOS.command"]
    elif sys.platform == "win32":
        env["APPDATA"] = str(work)
        themes = work / "Typora/themes"
        command = ["cmd.exe", "/d", "/c", "Install-Windows.cmd"]
    else:
        print("Native installer checks run only on macOS or Windows")
        return

    def install():
        subprocess.run(command, cwd=package, env=env, check=True,
                       stdin=subprocess.DEVNULL, timeout=15)

    themes.mkdir(parents=True, exist_ok=True)
    target = themes / f"{slug}.css"
    user = themes / f"{slug}.user.css"
    user.write_bytes(b"/* personal styles */")
    previous = {p: p.read_bytes() for p in themes.iterdir()}
    css = (package / "install" / target.name).read_bytes()
    install()
    if target.read_bytes() != css:
        raise ValueError(f"{slug}: fresh install mismatch")
    target.write_bytes(b"/* old version */")
    install()
    install()
    backups = list(themes.glob(f"{slug}.css.bak.*"))
    if len(backups) != 1 or backups[0].read_bytes() != b"/* old version */":
        raise ValueError(f"{slug}: update or repeat install backup mismatch")
    if target.read_bytes() != css or any(p.read_bytes() != data for p, data in previous.items()):
        raise ValueError(f"{slug}: unexpected change to installed files")
    print(f"{slug}: fresh, update, repeat and personal settings verified")


if __name__ == "__main__":
    check_links()
    with tempfile.TemporaryDirectory(prefix="Maple 安装 ") as directory:
        work = Path(directory)
        for slug in PREVIEWS:
            package = check_package(slug, work)
            check_install(slug, package, work / "home")
