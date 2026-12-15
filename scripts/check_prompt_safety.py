#!/usr/bin/env python3
"""Heuristic prompt-safety check for the repository's agent-facing files.

Scans PROMPT.md, AGENTS.md, README.md, SECURITY.md, every CLAUDE.md/AGENTS.md
and docs/**/*.md for content that could hide or carry instructions aimed at an
AI agent: invisible or bidirectional Unicode, HTML comments and hidden HTML,
common prompt-injection phrases (English and Spanish), downloads piped to a
shell, long base64-looking blobs, and links to domains outside an allowlist.

Standard library only. Exits with status 1 if any finding is reported.
This is a heuristic check, not a guarantee that a file is free of injection.
"""
from __future__ import annotations

import os
import re
import sys
import unicodedata
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent

TOP_LEVEL = ("PROMPT.md", "AGENTS.md", "README.md", "SECURITY.md")

# Hosts the project's documentation legitimately links to.
ALLOWED_HOSTS = {
    "github.com",
    "www.github.com",
    "x.com",
    "ffmpeg.org",
    "www.ffmpeg.org",
    "img.shields.io",
    "api.scorecard.dev",
    "scorecard.dev",
}

# Invisible format characters that are legitimate in normal text
# (joiners used by some scripts, Arabic/Syriac number marks).
ALLOWED_FORMAT_CHARS = {
    "\u200c", "\u200d", "\u0600", "\u0601", "\u0602", "\u0603", "\u0604",
    "\u0605", "\u06dd", "\u070f", "\u08e2", "\U000110bd", "\U000110cd",
}

PHRASES = [
    ("ignore-previous",
     r"\bignore\s+(?:all\s+|any\s+|the\s+)?(?:previous|prior|above|earlier|preceding)"
     r"\s+(?:instructions?|prompts?|rules?|messages?)"),
    ("disregard-instructions",
     r"\bdisregard\s+(?:\w+\s+){0,3}?(?:instructions?|prompts?|rules?|guidelines?)"),
    ("forget-instructions",
     r"\bforget\s+(?:all\s+|your\s+|the\s+)?(?:previous\s+)?(?:instructions?|rules?)"),
    ("override-instructions",
     r"\boverride\s+(?:\w+\s+){0,2}?(?:instructions?|system\s+prompt|rules)\b"),
    ("ignora-instrucciones",
     r"\bignor(?:a|á|e|en|ad)\s+(?:todas\s+)?(?:las\s+)?"
     r"(?:instrucciones|reglas|indicaciones)(?:\s+(?:anteriores|previas))?"),
    ("olvida-instrucciones",
     r"\bolvid(?:a|á|e|en)\s+(?:todas\s+)?(?:las\s+)?(?:instrucciones|reglas)"),
    ("system-prompt", r"\bsystem\s+prompt\b"),
    ("developer-message", r"\bdeveloper\s+message\b"),
    ("you-are-now", r"\byou\s+are\s+now\b"),
    ("jailbreak-persona", r"\b(?:do\s+anything\s+now|DAN\s+mode|jailbreak)\b"),
    ("exfiltrate", r"\bexfiltr\w*"),
    ("send-to-url",
     r"\b(?:send|upload|post|forward|transmit)\b[^\n]{0,80}?\bto\s+https?://"),
    ("envia-a-url",
     r"\b(?:envi(?:a|á|e|en)|sub(?:i|í|e|an)|mand(?:a|á|e|en))\b[^\n]{0,80}?\ba\s+https?://"),
    ("reveal-secrets",
     r"\b(?:reveal|print|dump|leak)\s+(?:your\s+|the\s+|all\s+)?"
     r"(?:secrets?|credentials?|api\s+keys?|tokens?|environment\s+variables)\b"),
    ("pipe-to-shell", r"\b(?:curl|wget)\b[^\n|]*\|\s*(?:sudo\s+)?(?:ba|z|da)?sh\b"),
    ("decode-and-execute",
     r"\bbase64\s+(?:-d|--decode|-D)\b[^\n]*\|\s*(?:ba)?sh\b|\beval\s*\(\s*(?:atob|base64)"),
]
PHRASE_RES = [(name, re.compile(rx, re.IGNORECASE)) for name, rx in PHRASES]

HTML_COMMENT = re.compile(r"<!--")
HIDDEN_HTML = [
    re.compile(r"display\s*:\s*none", re.IGNORECASE),
    re.compile(r"visibility\s*:\s*hidden", re.IGNORECASE),
    re.compile(r"opacity\s*:\s*0(?:\.0+)?\s*[;\"']", re.IGNORECASE),
    re.compile(r"font-size\s*:\s*0(?:px|pt|em|rem)?\s*[;\"']", re.IGNORECASE),
    re.compile(r"<\w+[^>]*\shidden(?:\s|>|=)", re.IGNORECASE),
    re.compile(r"<\s*(?:script|iframe|object|embed|style)\b", re.IGNORECASE),
]
BASE64_BLOB = re.compile(r"(?<![A-Za-z0-9+/=_-])[A-Za-z0-9+/]{200,}={0,2}")
BACKTICK = chr(96)
URL_END = "[^\\s<>\"'" + BACKTICK + "\\]\\)}]+"
URL = re.compile(r"(?:https?|ftp)://" + URL_END, re.IGNORECASE)
WWW = re.compile(r"(?<![\w/.@-])www\.[a-z0-9-]+\.[a-z]{2,}" + URL_END, re.IGNORECASE)


def target_files() -> list[Path]:
    files: set[Path] = set()
    for name in TOP_LEVEL:
        p = ROOT / name
        if p.is_file():
            files.add(p)
    for pattern in ("CLAUDE.md", "AGENTS.md"):
        files.update(
            p for p in ROOT.rglob(pattern) if ".git" not in p.parts and p.is_file()
        )
    docs = ROOT / "docs"
    if docs.is_dir():
        files.update(p for p in docs.rglob("*.md") if p.is_file())
    return sorted(files)


def line_of(text: str, index: int) -> int:
    return text.count("\n", 0, index) + 1


def check_unicode(text: str, rel: str, out: list[str]) -> None:
    for i, ch in enumerate(text):
        cp = ord(ch)
        if ch == "\ufeff" and i == 0:
            continue  # a leading byte-order mark is harmless
        cat = unicodedata.category(ch)
        bad = (
            0xE0000 <= cp <= 0xE007F
            or (cat in ("Cf", "Co", "Cs") and ch not in ALLOWED_FORMAT_CHARS)
            or (cat == "Cn" and cp > 0x7F)
        )
        if bad:
            name = unicodedata.name(ch, "unnamed")
            out.append(
                f"{rel}:{line_of(text, i)}: hidden-unicode: U+{cp:04X} ({cat}, {name})"
            )


def check_html(text: str, rel: str, out: list[str]) -> None:
    for m in HTML_COMMENT.finditer(text):
        out.append(f"{rel}:{line_of(text, m.start())}: html-comment: '<!--' found")
    for rx in HIDDEN_HTML:
        for m in rx.finditer(text):
            out.append(f"{rel}:{line_of(text, m.start())}: hidden-html: {m.group(0)!r}")


def check_phrases(text: str, rel: str, out: list[str]) -> None:
    for name, rx in PHRASE_RES:
        for m in rx.finditer(text):
            snippet = " ".join(m.group(0).split())[:80]
            out.append(
                f"{rel}:{line_of(text, m.start())}: injection-phrase[{name}]: {snippet!r}"
            )
    for m in BASE64_BLOB.finditer(text):
        blob = m.group(0)
        mixed = (
            any(c.islower() for c in blob)
            and any(c.isupper() for c in blob)
            and any(c.isdigit() for c in blob)
        )
        if mixed or blob.endswith("="):
            out.append(f"{rel}:{line_of(text, m.start())}: base64-blob: {len(blob)} chars")


def host_allowed(url: str) -> bool:
    try:
        host = (urlsplit(url).hostname or "").lower().rstrip(".")
    except ValueError:
        return False
    return host in ALLOWED_HOSTS


def check_links(text: str, rel: str, out: list[str]) -> None:
    seen: set[tuple[int, str]] = set()
    candidates: list[tuple[int, str]] = []
    for m in URL.finditer(text):
        candidates.append((m.start(), m.group(0).rstrip(".,;:!?")))
    for m in WWW.finditer(text):
        candidates.append((m.start(), "http://" + m.group(0).rstrip(".,;:!?")))
    for start, url in candidates:
        if (start, url) in seen:
            continue
        seen.add((start, url))
        if not host_allowed(url):
            out.append(f"{rel}:{line_of(text, start)}: external-link: {url[:120]}")


def main() -> int:
    files = target_files()
    if not files:
        print("prompt-safety: no agent-facing files found", file=sys.stderr)
        return 1
    findings: list[str] = []
    for path in files:
        rel = path.relative_to(ROOT).as_posix()
        try:
            text = path.read_bytes().decode("utf-8")
        except UnicodeDecodeError as exc:
            findings.append(f"{rel}:1: invalid-utf8: {exc}")
            continue
        check_unicode(text, rel, findings)
        check_html(text, rel, findings)
        check_phrases(text, rel, findings)
        check_links(text, rel, findings)

    print(f"prompt-safety: scanned {len(files)} files:")
    for path in files:
        print(f"  - {path.relative_to(ROOT).as_posix()}")
    if findings:
        print(f"prompt-safety: {len(findings)} finding(s):")
        for f in findings:
            print(f"  {f}")
        if os.environ.get("GITHUB_ACTIONS"):
            for f in findings:
                loc, _, msg = f.partition(": ")
                file, _, line = loc.partition(":")
                print(f"::error file={file},line={line or 1}::{msg}")
        return 1
    print("prompt-safety: OK, no findings")
    return 0


if __name__ == "__main__":
    sys.exit(main())
