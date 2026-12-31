"""Take the photos you attached to old Claude Code chats about an ad and save them as files.

Usage: python recover_photos.py "<part of the ad title>" <output folder>
Reads the chat logs on this computer only and sends nothing anywhere. Skips screenshots: it takes
images from your own messages.
"""
import base64
import hashlib
import json
import pathlib
import sys


def own_images(log):
    for line in log.open(encoding="utf-8", errors="replace"):
        if '"base64"' not in line:
            continue
        try:
            entry = json.loads(line)
        except json.JSONDecodeError:
            continue
        content = (entry.get("message") or {}).get("content")
        if entry.get("type") != "user" or not isinstance(content, list):
            continue
        for block in content:
            source = block.get("source") or {}
            if block.get("type") == "image" and source.get("type") == "base64":
                yield entry.get("timestamp", "")[:16], source


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    needle = json.dumps(sys.argv[1], ensure_ascii=False)[1:-1].lower().encode("utf-8")
    out = pathlib.Path(sys.argv[2])
    seen = set()
    for log in sorted(pathlib.Path.home().glob(".claude/projects/*/*.jsonl"), key=lambda p: p.stat().st_mtime):
        with log.open("rb") as handle:
            if not any(needle in line.lower() for line in handle):
                continue
        for when, source in own_images(log):
            data = base64.b64decode(source["data"])
            digest = hashlib.sha256(data).hexdigest()
            if digest in seen:
                continue
            seen.add(digest)
            out.mkdir(parents=True, exist_ok=True)
            name = out / f"{len(seen):02d}.{source.get('media_type', 'image/jpeg').split('/')[-1].replace('jpeg', 'jpg')}"
            name.write_bytes(data)
            print(name, len(data), when, log.stem[:8])
    print(f"{len(seen)} photo(s)" if seen else "No photos found for this title.")


if __name__ == "__main__":
    main()
