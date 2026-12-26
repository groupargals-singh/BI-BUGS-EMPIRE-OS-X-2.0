#!/usr/bin/env python3
"""Validate local Markdown links and fenced-code balance in the repository."""
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlparse

ROOT = Path(__file__).resolve().parents[1]
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")


def validate(root=ROOT):
    root = Path(root)
    files = sorted(path for path in root.rglob("*.md") if ".git" not in path.parts)
    errors = []
    link_count = 0
    fence_count = 0
    for source in files:
        content = source.read_text(encoding="utf-8")
        fence = None
        for line_no, line in enumerate(content.splitlines(), 1):
            match = re.match(r"^\s*(`{3,}|~{3,})", line)
            if match:
                marker = match.group(1)
                if fence is None:
                    fence = (marker[0], len(marker))
                elif marker[0] == fence[0] and len(marker) >= fence[1]:
                    fence = None
                fence_count += 1
        if fence is not None:
            errors.append(f"{source.relative_to(root)}: unclosed {fence[0]} fence")
        for match in LINK_RE.finditer(content):
            destination = match.group(1).strip().split()[0].strip("<>")
            parsed = urlparse(destination)
            if parsed.scheme or parsed.netloc or destination.startswith("#"):
                continue
            target_text = unquote(parsed.path)
            if not target_text:
                continue
            target = (source.parent / target_text).resolve()
            link_count += 1
            if not target.exists():
                errors.append(f"{source.relative_to(root)}: broken local link {destination}")
    if errors:
        raise ValueError("; ".join(errors))
    return {"status": "PASS", "markdown_files": len(files), "local_links": link_count, "fence_markers": fence_count}


def main():
    try:
        result = validate()
    except (OSError, ValueError) as exc:
        print("Markdown integrity validation: FAIL")
        print(exc)
        return 1
    print("Markdown integrity validation: PASS")
    print(result)
    return 0


if __name__ == "__main__":
    sys.exit(main())
