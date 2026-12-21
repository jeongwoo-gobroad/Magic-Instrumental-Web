# SPDX-License-Identifier: GPL-3.0-only
"""Stage a reviewed landing page or verify the published GitHub Pages files."""

import argparse
import hashlib
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import URLError
from urllib.request import urlopen

SITE = "https://jeongwoo-gobroad.github.io/Magic-Instrumental-Web/"
PLAYER = "https://jeongwoo-gobroad.github.io/Magic-Instrumental/"
REPO = "jeongwoo-gobroad/Magic-Instrumental"
PUBLIC = Path(__file__).resolve().parent / "docs"


class PreviewMarkup(HTMLParser):
    def __init__(self):
        super().__init__()
        self.pictures = []
        self.picture = None
        self.social = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "meta" and attrs.get("property") == "og:image":
            self.social.append(attrs.get("content"))
        if tag == "picture":
            self.picture = []
        elif self.picture is not None and tag == "img":
            self.picture.append(("img", attrs.get("src")))
        elif self.picture is not None and tag == "source":
            if re.fullmatch(r"\(prefers-color-scheme:\s*dark\)", attrs.get("media") or ""):
                self.picture.append(("dark", attrs.get("srcset")))

    def handle_endtag(self, tag):
        if tag == "picture":
            self.pictures.append(self.picture)
            self.picture = None


def previews(version, html):
    origin = f"https://raw.githubusercontent.com/{REPO}/v{version}/docs/images/"
    if tuple(map(int, version.split("."))) < (4, 0, 0):
        # 3.6.2로 되돌릴 때는 웹 재생기 화면 한 장만 대조한다.
        return [("src", origin + "web-hero.png", "web-hero.png")]
    light = origin + "desktop-light.png"
    dark = origin + "desktop-dark.png"
    markup = PreviewMarkup()
    markup.feed(html)
    markup.close()
    if markup.pictures.count([("dark", dark), ("img", light)]) != 1:
        raise SystemExit("Expected a dark source and a light desktop image in one picture.")
    if markup.social != [SITE + "web-hero.png"]:
        raise SystemExit("Expected the absolute Pages URL for og:image.")
    return [("src", light, "web-hero.png"), ("srcset", dark, "web-hero-dark.png")]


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
    for link in [SITE, PLAYER, PLAYER + "#ensemble", *(release + name for name in names)]:
        if f'href="{link}"' not in html:
            raise SystemExit(f"Missing link: {link}")
    images = previews(version, html)
    for attribute, url, _ in images:
        if html.count(f'{attribute}="{url}"') != 1:
            raise SystemExit(f"Missing or duplicate screenshot: {url}")

    # Check the entire release before writing any Pages file.
    sums = download(release + "SHA256SUMS.txt").decode("utf-8").splitlines()
    for name in names:
        digest = hashlib.sha256(download(release + name)).hexdigest()
        if f"{digest}  {name}" not in sums:
            raise SystemExit(f"Checksum mismatch for {name}")
    files = {}
    for attribute, url, name in images:
        local = source / "docs/images" / url.rsplit("/", 1)[-1]
        image = local.read_bytes()
        if image != download(url):
            raise SystemExit(f"Screenshot differs from the release tag: {local.name}")
        files[name] = image
        html = html.replace(f'{attribute}="{url}"', f'{attribute}="./{name}"')
    files["index.html"] = html.encode("utf-8")
    return files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Reviewed Magic-Instrumental checkout")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="Compare without writing")
    mode.add_argument("--live", action="store_true", help="Also check live root, HTML and images")
    args = parser.parse_args()
    files = prepare(args.source)
    for name, data in files.items():
        path = PUBLIC / name
        if args.check or args.live:
            if not path.is_file() or path.read_bytes() != data:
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
