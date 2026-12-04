#!/usr/bin/env python3
"""Scan the public guides for details that must never be published.

Usage: check_public.py [folder-or-file ...]   (default: the repository root)

General rules, always on:
- IPv4 and IPv6 addresses outside the documentation ranges (192.0.2.0/24, 198.51.100.0/24,
  203.0.113.0/24, 2001:db8::/32) and loopback / unspecified;
- email addresses outside example.com;
- host names under private suffixes (.lan, .local, .internal, .home.arpa, .localdomain);
- strings shaped like keys or tokens.

Private words (host, people and project names) never live in this repository. Set the
environment variable PARALLAX_PUBLIC_DENYLIST to a text file with one word per line
(# starts a comment). Without it the word check is skipped with a NOTE, as in CI.
"""
import ipaddress
import os
import re
import sys
from pathlib import Path

DENYLIST_ENV = "PARALLAX_PUBLIC_DENYLIST"
SCANNED_SUFFIXES = {".md", ".yml", ".yaml", ".html", ".txt", ".toml", ".json", ".css", ".js"}
SKIPPED_PARTS = {".git", "tests", "scripts", "site", "__pycache__", ".venv"}

ALLOWED_NETWORKS = [ipaddress.ip_network(net) for net in (
    "192.0.2.0/24", "198.51.100.0/24", "203.0.113.0/24", "127.0.0.0/8", "0.0.0.0/32",
    "2001:db8::/32", "::1/128", "::/128")]

IPV4 = re.compile(r"(?<![\w.])(\d{1,3}(?:\.\d{1,3}){3})(?![\w.])")
IPV6 = re.compile(r"(?<![\w:])((?:[0-9A-Fa-f]{0,4}:){2,7}[0-9A-Fa-f]{0,4})(?![\w:])")
EMAIL = re.compile(r"[\w.+-]+@([\w-]+(?:\.[\w-]+)+)")
PRIVATE_HOSTNAME = re.compile(r"\b[a-z0-9-]+(?:\.[a-z0-9-]+)*\.(?:lan|local|internal|home\.arpa|localdomain)\b",
                              re.IGNORECASE)
SECRET_SHAPES = re.compile(r"tskey-[\w-]+|ghp_[A-Za-z0-9]{30,}|github_pat_\w{20,}|sk-[A-Za-z0-9_-]{20,}|"
                           r"-----BEGIN [A-Z ]*PRIVATE KEY-----")


def _address_problem(text):
    try:
        address = ipaddress.ip_address(text)
    except ValueError:
        return None  # not an address: a time such as 12:30:45, or a version number
    if any(address.version == network.version and address in network for network in ALLOWED_NETWORKS):
        return None
    return f"address {text} is not a documentation example"


def parse_denylist(text):
    """One private word per line; blank lines and lines starting with # are ignored."""
    words = []
    for line in text.splitlines():
        word = line.strip()
        if word and not word.startswith("#"):
            words.append(word)
    return words


def find_problems(text, denied_words=()):
    """Return (line number, reason) for every line that must not be published."""
    lowered_words = [word.lower() for word in denied_words]
    problems = []
    for number, line in enumerate(text.splitlines(), start=1):
        for pattern in (IPV4, IPV6):
            for match in pattern.finditer(line):
                reason = _address_problem(match.group(1))
                if reason:
                    problems.append((number, reason))
        for match in EMAIL.finditer(line):
            domain = match.group(1).lower()
            if domain != "example.com" and not domain.endswith(".example.com"):
                problems.append((number, f"email address at {domain}"))
        for match in PRIVATE_HOSTNAME.finditer(line):
            problems.append((number, f"private host name {match.group(0)}"))
        if SECRET_SHAPES.search(line):
            problems.append((number, "looks like a key or token"))
        lowered = line.lower()
        for index, word in enumerate(lowered_words):
            if word in lowered:
                # Report the position, not the word: the output may be shown in public CI logs.
                problems.append((number, f"private word #{index + 1} from the denylist"))
    return problems


def _files(paths):
    for path in paths:
        if path.is_file():
            yield path
            continue
        for candidate in sorted(path.rglob("*")):
            relative = candidate.relative_to(path).parts
            if candidate.is_file() and candidate.suffix in SCANNED_SUFFIXES \
                    and not SKIPPED_PARTS.intersection(relative):
                yield candidate


def _load_denylist():
    location = os.environ.get(DENYLIST_ENV)
    if not location:
        print(f"NOTE: {DENYLIST_ENV} is not set, so private words were not checked "
              "(general rules only).")
        return []
    path = Path(location)
    if not path.is_file():
        raise FileNotFoundError(f"{DENYLIST_ENV} names a file that does not exist")
    return parse_denylist(path.read_text(encoding="utf-8"))


def main(arguments):
    try:
        denied_words = _load_denylist()
    except (OSError, FileNotFoundError) as error:
        print(f"ERROR: {error}")
        return 2
    paths = [Path(arg) for arg in arguments] or [Path(__file__).resolve().parent.parent]
    found = 0
    for file in _files(paths):
        for number, reason in find_problems(file.read_text(encoding="utf-8", errors="replace"), denied_words):
            print(f"{file}:{number}: {reason}")
            found += 1
    if found:
        print(f"{found} problem(s): fix them before publishing.")
        return 1
    suffix = f" (with {len(denied_words)} private words)" if denied_words else ""
    print(f"No private details found{suffix}.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
