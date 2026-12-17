"""
Python Automation Bot
=====================
A dependency-free command-line automation bot written in pure Python.

Author  : Shareya Islam (DEVELOPER)
GitHub  : shareyaislam02-bot  (https://github.com/shareyaislam02-bot)
Email   : shareyaislam02@gmail.com

What it can do
--------------
1. organize       Sort files in a folder into subfolders by type.
2. rename         Batch-rename files with a prefix and numbering.
3. clean-csv      Remove duplicate and empty rows from a CSV file.
4. check          Check whether websites are online (HTTP status).
5. extract        Extract email addresses and links from a text file.
6. backup         Back up a folder into a timestamped .zip archive.
7. report         Print a summary report of a folder (counts & sizes).
8. password       Generate a strong random password.
9. remind         Wait a number of seconds, then print a reminder.

Examples
--------
    python automation_bot.py organize ~/Downloads --dry-run
    python automation_bot.py rename ./photos holiday
    python automation_bot.py clean-csv data.csv clean_data.csv
    python automation_bot.py check https://example.com https://github.com
    python automation_bot.py extract notes.txt
    python automation_bot.py backup ./project
    python automation_bot.py report ./project
    python automation_bot.py password --length 20
    python automation_bot.py remind 60 "Take a break!"
"""

from __future__ import annotations

import argparse
import csv
import re
import secrets
import shutil
import string
import sys
import time
import urllib.error
import urllib.request
import zipfile
from collections import Counter
from datetime import datetime
from pathlib import Path

CATEGORIES: dict[str, set[str]] = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg", ".bmp"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".md", ".odt", ".rtf"},
    "Spreadsheets": {".csv", ".xls", ".xlsx", ".ods"},
    "Presentations": {".ppt", ".pptx", ".odp"},
    "Audio": {".mp3", ".wav", ".ogg", ".flac", ".m4a"},
    "Video": {".mp4", ".mkv", ".avi", ".mov", ".webm"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Code": {".py", ".js", ".ts", ".html", ".css", ".java", ".c", ".cpp", ".json"},
}
EXTENSION_TO_CATEGORY = {
    ext: category for category, exts in CATEGORIES.items() for ext in exts
}


def unique_path(path: Path) -> Path:
    """Return a non-existing version of *path* by adding (1), (2), ..."""
    if not path.exists():
        return path
    counter = 1
    while True:
        candidate = path.with_name(f"{path.stem} ({counter}){path.suffix}")
        if not candidate.exists():
            return candidate
        counter += 1


def cmd_organize(folder: Path, dry_run: bool = False) -> int:
    """Sort files in *folder* into subfolders based on file type."""
    if not folder.is_dir():
        print(f"Not a folder: {folder}")
        return 1
    moved = 0
    for item in sorted(folder.iterdir()):
        if not item.is_file():
            continue
        category = EXTENSION_TO_CATEGORY.get(item.suffix.lower(), "Others")
        target_dir = folder / category
        target = unique_path(target_dir / item.name)
        print(f"{'[dry-run] ' if dry_run else ''}{item.name}  ->  {category}/")
        if not dry_run:
            target_dir.mkdir(exist_ok=True)
            shutil.move(str(item), str(target))
        moved += 1
    print(f"{'Would move' if dry_run else 'Moved'} {moved} file(s).")
    return 0


def cmd_rename(folder: Path, prefix: str, dry_run: bool = False) -> int:
    """Batch-rename files in *folder* to prefix_001, prefix_002, ..."""
    if not folder.is_dir():
        print(f"Not a folder: {folder}")
        return 1
    files = sorted(p for p in folder.iterdir() if p.is_file())
    for index, item in enumerate(files, start=1):
        new_name = f"{prefix}_{index:03d}{item.suffix.lower()}"
        print(f"{'[dry-run] ' if dry_run else ''}{item.name}  ->  {new_name}")
        if not dry_run and item.name != new_name:
            item.rename(unique_path(folder / new_name))
    print(f"{'Would rename' if dry_run else 'Renamed'} {len(files)} file(s).")
    return 0


def cmd_clean_csv(source: Path, destination: Path) -> int:
    """Remove duplicate and completely empty rows from a CSV file."""
    if not source.is_file():
        print(f"File not found: {source}")
        return 1
    with source.open(newline="", encoding="utf-8-sig") as handle:
        rows = list(csv.reader(handle))
    seen: set[tuple[str, ...]] = set()
    cleaned: list[list[str]] = []
    for row in rows:
        key = tuple(cell.strip() for cell in row)
        if not any(key) or key in seen:
            continue
        seen.add(key)
        cleaned.append([cell.strip() for cell in row])
    with destination.open("w", newline="", encoding="utf-8") as handle:
        csv.writer(handle).writerows(cleaned)
    print(f"{len(rows)} row(s) in -> {len(cleaned)} row(s) out: {destination}")
    return 0


def cmd_check(urls: list[str], timeout: float = 10.0) -> int:
    """Check whether each URL is reachable and print its HTTP status."""
    failures = 0
    for url in urls:
        if not url.startswith(("http://", "https://")):
            url = "https://" + url
        request = urllib.request.Request(url, headers={"User-Agent": "automation-bot/1.0"})
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                print(f"OK {response.status}  {url}")
        except urllib.error.HTTPError as error:
            print(f"HTTP {error.code}  {url}")
            failures += 1
        except Exception as error:
            print(f"DOWN  {url}  ({error})")
            failures += 1
    return 1 if failures else 0


def cmd_extract(source: Path) -> int:
    """Extract unique email addresses and links from a text file."""
    if not source.is_file():
        print(f"File not found: {source}")
        return 1
    text = source.read_text(encoding="utf-8", errors="ignore")
    emails = sorted(set(re.findall(r"[\w.+-]+@[\w-]+\.[\w.-]+", text)))
    links = sorted(set(re.findall(r"https?://[^\s\"'<>]+", text)))
    print(f"Emails ({len(emails)}):")
    for email in emails:
        print(f"   {email}")
    print(f"Links ({len(links)}):")
    for link in links:
        print(f"   {link}")
    return 0


def cmd_backup(folder: Path, output: Path | None = None) -> int:
    """Back up *folder* into a timestamped .zip archive."""
    if not folder.is_dir():
        print(f"Not a folder: {folder}")
        return 1
    if output is None:
        stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output = folder.parent / f"{folder.name}_backup_{stamp}.zip"
    count = 0
    with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED) as archive:
        for item in folder.rglob("*"):
            if item.is_file():
                archive.write(item, item.relative_to(folder.parent))
                count += 1
    print(f"Backed up {count} file(s) -> {output}")
    return 0


def cmd_report(folder: Path) -> int:
    """Print a summary of file counts and sizes in *folder*."""
    if not folder.is_dir():
        print(f"Not a folder: {folder}")
        return 1
    files = [p for p in folder.rglob("*") if p.is_file()]
    by_extension = Counter(p.suffix.lower() or "(no extension)" for p in files)
    total_bytes = sum(p.stat().st_size for p in files)
    print(f"{folder}: {len(files)} file(s), {total_bytes / 1024:.1f} KB total")
    for extension, count in by_extension.most_common():
        print(f"   {extension:<16} {count}")
    return 0


def cmd_password(length: int = 16) -> int:
    """Generate a strong random password."""
    if length < 8:
        print("Password length must be at least 8.")
        return 1
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*()-_=+"
    print("".join(secrets.choice(alphabet) for _ in range(length)))
    return 0


def cmd_remind(seconds: float, message: str) -> int:
    """Wait *seconds*, then print a reminder message."""
    print(f"Reminder set for {seconds:g} second(s)...")
    time.sleep(seconds)
    print(message)
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="automation_bot",
        description="Python Automation Bot - automate everyday tasks from the terminal.",
    )
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("organize", help="Sort files into subfolders by type")
    p.add_argument("folder", type=Path)
    p.add_argument("--dry-run", action="store_true", help="Preview only, move nothing")
    p = sub.add_parser("rename", help="Batch-rename files with a prefix")
    p.add_argument("folder", type=Path)
    p.add_argument("prefix")
    p.add_argument("--dry-run", action="store_true", help="Preview only, rename nothing")
    p = sub.add_parser("clean-csv", help="Remove duplicate/empty CSV rows")
    p.add_argument("source", type=Path)
    p.add_argument("destination", type=Path)
    p = sub.add_parser("check", help="Check whether websites are online")
    p.add_argument("urls", nargs="+")
    p = sub.add_parser("extract", help="Extract emails and links from a text file")
    p.add_argument("source", type=Path)
    p = sub.add_parser("backup", help="Back up a folder to a .zip archive")
    p.add_argument("folder", type=Path)
    p.add_argument("-o", "--output", type=Path, default=None)
    p = sub.add_parser("report", help="Summarize a folder's files")
    p.add_argument("folder", type=Path)
    p = sub.add_parser("password", help="Generate a strong random password")
    p.add_argument("--length", type=int, default=16)
    p = sub.add_parser("remind", help="Print a reminder after a delay")
    p.add_argument("seconds", type=float)
    p.add_argument("message")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "organize":
        return cmd_organize(args.folder, dry_run=args.dry_run)
    if args.command == "rename":
        return cmd_rename(args.folder, args.prefix, dry_run=args.dry_run)
    if args.command == "clean-csv":
        return cmd_clean_csv(args.source, args.destination)
    if args.command == "check":
        return cmd_check(args.urls)
    if args.command == "extract":
        return cmd_extract(args.source)
    if args.command == "backup":
        return cmd_backup(args.folder, output=args.output)
    if args.command == "report":
        return cmd_report(args.folder)
    if args.command == "password":
        return cmd_password(length=args.length)
    if args.command == "remind":
        return cmd_remind(args.seconds, args.message)
    return 2


if __name__ == "__main__":
    sys.exit(main())
