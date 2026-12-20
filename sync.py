# SPDX-License-Identifier: GPL-3.0-only
"""Stage a reviewed landing page or verify the published GitHub Pages files."""

import argparse
import hashlib
import re
from pathlib import Path
from urllib.error import URLError
from urllib.request import urlopen

SITE = "https://jeongwoo-gobroad.github.io/Magic-Instrumental-Web/"
PLAYER = "https://jeongwoo-gobroad.github.io/Magic-Instrumental/"
REPO = "jeongwoo-gobroad/Magic-Instrumental"
PUBLIC = Path(__file__).resolve().parent / "docs"


def download(url):
    try:
        with urlopen(url, timeout=45) as response:
            if response.status != 200 or not response.url.startswith("https://"):
                raise SystemExit(f"Unexpected response for {url}")
            return response.read()
    except (URLError, TimeoutError) as error:
        raise SystemExit(f"Could not verify {url} ({error})") from error


def prepare(source):
    html = (source / "landing/index.html").read_text(encoding="utf-8")
    prefix = f"https://github.com/{REPO}/releases/download/"
    versions = set(re.findall(re.escape(prefix) + r"v(\d+\.\d+\.\d+)/", html))
    if len(versions) != 1:
        raise SystemExit("Expected a single version for both downloads.")
    version = versions.pop()
    release = f"{prefix}v{version}/"
    names = [f"Magic-Instrumental-{version}.zip", "Magic-Instrumental-Updater.zip"]
    hero = f"https://raw.githubusercontent.com/{REPO}/v{version}/docs/images/web-hero.png"
    for link in [SITE, PLAYER, PLAYER + "#ensemble", *(release + name for name in names)]:
        if f'href="{link}"' not in html:
            raise SystemExit(f"Missing link: {link}")
    if html.count(f'src="{hero}"') != 1:
        raise SystemExit("Expected the release's player screenshot.")

    # Check the actual assets before changing either public file.
    sums = download(release + "SHA256SUMS.txt").decode("utf-8").splitlines()
    for name in names:
        digest = hashlib.sha256(download(release + name)).hexdigest()
        if f"{digest}  {name}" not in sums:
            raise SystemExit(f"Checksum mismatch for {name}")
    image = (source / "docs/images/web-hero.png").read_bytes()
    if image != download(hero):
        raise SystemExit("Local screenshot differs from the release tag.")
    return {
        "index.html": html.replace(hero, "./web-hero.png").encode("utf-8"),
        "web-hero.png": image,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Reviewed Magic-Instrumental checkout")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="Compare without writing")
    mode.add_argument("--live", action="store_true", help="Also check both live HTML URLs and PNG")
    args = parser.parse_args()
    files = prepare(args.source)
    for name, data in files.items():
        path = PUBLIC / name
        if args.check or args.live:
            if path.read_bytes() != data:
                raise SystemExit(f"Stale copy: {name}")
        else:
            path.write_bytes(data)
        if args.live and download(SITE + name) != data:
            raise SystemExit(f"Published bytes differ: {name}")
    if args.live and download(SITE) != files["index.html"]:
        raise SystemExit("Published root HTML differs.")
    scope = "live" if args.live else "local"
    print(f"Verified release assets and {scope} Pages files.")


if __name__ == "__main__":
    main()
