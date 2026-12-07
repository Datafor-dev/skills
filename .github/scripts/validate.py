#!/usr/bin/env python3
"""Checks the skills repository. Standard library only.

- Every skills/<folder>/SKILL.md opens with YAML frontmatter holding a non-empty
  `name` and `description` (Agent Skills spec: https://agentskills.io/specification).
- `name` is lowercase letters, digits and single hyphens, at most 64 characters,
  and equals the folder name. `description` is at most 1024 characters.
- Every .json file parses, and the plugin name in .claude-plugin/plugin.json
  matches its entry in .claude-plugin/marketplace.json.

The frontmatter reader accepts a strict subset of YAML: `key: value` lines with
plain, 'single-quoted' or "double-quoted" values, `|` / `>` blocks, and nested
mappings (such as `metadata:`) that it skips. Quote a value that contains ": " or " #".

Run: python3 .github/scripts/validate.py
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
KEY_RE = re.compile(r"^([A-Za-z0-9_-]+):(?:[ \t]+(.*))?$")
PLAIN_START = tuple("-?:,[]{}#&*!|>'\"%@`")
SKIP_DIRS = {".git", "node_modules"}

errors: list[str] = []
warnings: list[str] = []


def rel(path: Path) -> str:
    return str(path.relative_to(ROOT))


def scalar(raw: str) -> str:
    if raw.startswith('"'):
        if len(raw) < 2 or not raw.endswith('"'):
            raise ValueError("unterminated double-quoted value")
        return json.loads(raw)
    if raw.startswith("'"):
        if len(raw) < 2 or not raw.endswith("'"):
            raise ValueError("unterminated single-quoted value")
        return raw[1:-1].replace("''", "'")
    if raw.startswith(PLAIN_START) or ": " in raw or " #" in raw or raw.endswith(":"):
        raise ValueError(f"quote this value: {raw[:60]!r}")
    return raw


def frontmatter(text: str) -> dict:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("must start with a '---' frontmatter line")
    end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
    if end is None:
        raise ValueError("frontmatter is not closed with '---'")
    data: dict = {}
    i = 1
    while i < end:
        line = lines[i]
        if not line.strip() or line.lstrip().startswith("#"):
            i += 1
            continue
        match = KEY_RE.match(line)
        if not match:
            raise ValueError(f"line {i + 1}: expected 'key: value', got {line[:60]!r}")
        key, raw = match.group(1), (match.group(2) or "").strip()
        if key in data:
            raise ValueError(f"duplicate key '{key}'")
        i += 1
        block = []
        while i < end and (not lines[i].strip() or lines[i][0] in " \t"):
            block.append(lines[i].strip())
            i += 1
        if raw in ("|", "|-", "|+", ">", ">-", ">+"):
            data[key] = ("\n" if raw[0] == "|" else " ").join(block).strip()
        elif raw == "":
            data[key] = {} if any(block) else ""
        else:
            data[key] = " ".join([scalar(raw)] + [b for b in block if b]).strip()
    return data


def check_skill(folder: Path) -> None:
    path = folder / "SKILL.md"
    if not path.is_file():
        errors.append(f"{rel(folder)}: missing SKILL.md")
        return
    text = path.read_text(encoding="utf-8")
    try:
        meta = frontmatter(text)
    except ValueError as exc:
        errors.append(f"{rel(path)}: {exc}")
        return
    name, description = meta.get("name"), meta.get("description")
    if not isinstance(name, str) or not name:
        errors.append(f"{rel(path)}: frontmatter needs a non-empty 'name'")
    else:
        if len(name) > 64 or not NAME_RE.match(name):
            errors.append(f"{rel(path)}: name '{name}' must be lowercase letters, digits and single hyphens, max 64")
        if name != folder.name:
            errors.append(f"{rel(path)}: name '{name}' must equal the folder name '{folder.name}'")
        if "claude" in name or "anthropic" in name:
            errors.append(f"{rel(path)}: name '{name}' uses a reserved word")
    if not isinstance(description, str) or not description:
        errors.append(f"{rel(path)}: frontmatter needs a non-empty 'description'")
    else:
        if len(description) > 1024:
            errors.append(f"{rel(path)}: description is {len(description)} characters, max 1024")
        if re.search(r"<[A-Za-z/]", description):
            errors.append(f"{rel(path)}: description must not contain XML tags")
    lines = text.count("\n") + 1
    if lines > 500:
        errors.append(f"{rel(path)}: {lines} lines; keep SKILL.md under 500 and move detail to references/")
    elif lines > 150:
        warnings.append(f"{rel(path)}: {lines} lines; aim for about 150")


def load_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, UnicodeDecodeError) as exc:
        errors.append(f"{rel(path)}: invalid JSON: {exc}")
        return None


def check_json() -> None:
    for path in sorted(ROOT.rglob("*.json")):
        if not SKIP_DIRS.intersection(path.relative_to(ROOT).parts):
            load_json(path)

    marketplace_path = ROOT / ".claude-plugin" / "marketplace.json"
    marketplace = load_json(marketplace_path) if marketplace_path.is_file() else None
    if not isinstance(marketplace, dict):
        errors.append(".claude-plugin/marketplace.json: missing or not an object")
        return
    for field in ("name", "owner", "plugins"):
        if field not in marketplace:
            errors.append(f".claude-plugin/marketplace.json: missing '{field}'")
    for entry in marketplace.get("plugins", []):
        source = entry.get("source")
        if not isinstance(source, str) or not source.startswith("./") or ".." in source:
            continue
        manifest_path = (ROOT / source / ".claude-plugin" / "plugin.json").resolve()
        manifest = load_json(manifest_path) if manifest_path.is_file() else None
        if isinstance(manifest, dict) and manifest.get("name") != entry.get("name"):
            errors.append(
                f"marketplace entry '{entry.get('name')}' and {rel(manifest_path)} name "
                f"'{manifest.get('name')}' must match"
            )


def main() -> int:
    skills_dir = ROOT / "skills"
    folders = sorted(p for p in skills_dir.iterdir() if p.is_dir()) if skills_dir.is_dir() else []
    if not folders:
        errors.append("skills/: no skill folders found")
    for folder in folders:
        check_skill(folder)
    check_json()

    for message in warnings:
        print(f"warning: {message}")
    for message in errors:
        print(f"error: {message}")
    if errors:
        print(f"\n{len(errors)} error(s)")
        return 1
    print(f"OK: {len(folders)} skills, JSON files valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
