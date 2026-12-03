"""Check public Kotama pages and representative downstream data without authentication."""
import json
import re
import sys
import urllib.parse
import urllib.request

PAGES = "https://koda24-cell.github.io/"
GAME = PAGES + "kotama-no-bouken/"
OFFICIAL = PAGES + "kotama-official-site/"
PROGRESS = PAGES + "kotama-3d-progress/"
STUDIO = PAGES + "koda24-cell-illustration-ai-studio/"
REGISTRY = "https://raw.githubusercontent.com/koda24-cell/kotama-3d-progress/3d-progress-data/"


def fetch(url, limit=2_000_000, headers=None):
    if not url.startswith((PAGES, REGISTRY)):
        raise ValueError("URL is outside the public Kotama endpoints")
    encoded = urllib.parse.quote(url, safe=":/%?=&")
    with urllib.request.urlopen(urllib.request.Request(encoded, headers=headers or {}),
                                timeout=15) as response:
        return response.read(limit)


def check_page(url, marker):
    if marker.encode() not in fetch(url):
        raise ValueError("expected page content is missing")


def check_png(url):
    if fetch(url, 8) != b"\x89PNG\r\n\x1a\n":
        raise ValueError("PNG header is missing")


def official_game():
    config = fetch(OFFICIAL + "site-config.js").decode()
    if GAME not in config:
        raise ValueError("official site does not point to the public game")
    check_page(GAME, "<title>")


def progress_data():
    models = json.loads(fetch(REGISTRY + "index.json"))["models"]
    path = next((image["path"] for model in models for image in model.get("images", [])
                 if re.fullmatch(r"renders/[a-z0-9_-]+/[a-f0-9]{64}\.png", image["path"])), None)
    if not path:
        raise ValueError("no render found in registry")
    check_png(REGISTRY + path)


def shop_data():
    items = json.loads(fetch(STUDIO + "shop-assignments.json"))["items"]
    path = items[0]["image"] if items else ""
    if not re.fullmatch(r"runs/[a-zA-Z0-9/._-]+\.png", path) or ".." in path:
        raise ValueError("no valid shop image in manifest")
    check_png(STUDIO + path)


def game_audio():
    header = fetch(GAME + "assets/music/Final%20Battle%20Arc.mp3", 3,
                   {"Range": "bytes=0-4095"})
    if header[:3] != b"ID3" and not (
            len(header) >= 2 and header[0] == 0xFF and header[1] & 0xE0 == 0xE0):
        raise ValueError("MP3 header is missing")


def main():
    checks = {
        "Official site": lambda: check_page(OFFICIAL, "コタマのぼうけん"),
        "Official site → public game": official_game,
        "Public game → BGM sample": game_audio,
        "3D progress page": lambda: check_page(PROGRESS, "3D制作進捗"),
        "3D progress → registry and PNG": progress_data,
        "Illustration Studio": lambda: check_page(STUDIO, "Illustration AI Studio"),
        "Studio shop → manifest and PNG": shop_data,
    }
    failures = 0
    print("## Public site connections\n")
    for name, check in checks.items():
        try:
            check()
        except (OSError, ValueError, KeyError, TypeError) as exc:
            print(f"- FAIL {name} ({exc})")
            failures += 1
        else:
            print(f"- PASS {name}")
    return int(failures != 0)


if __name__ == "__main__":
    sys.exit(main())
