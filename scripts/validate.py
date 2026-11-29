#!/usr/bin/env python3
"""Validate the generated packages. Exit code 1 if any check fails.

Checks: JSON manifests, SKILL.md front matter, references that resolve, the Kiro
steering front matter, that the generated folders are in sync with core/, and that
the Claude Code SessionStart command really prints the router.
"""
import filecmp
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
errors: list[str] = []
checks = 0


def check(cond: bool, msg: str) -> None:
    global checks
    checks += 1
    if not cond:
        errors.append(msg)


def load_json(path: Path):
    try:
        return json.loads(path.read_text())
    except Exception as exc:  # noqa: BLE001
        check(False, f"{path.relative_to(ROOT)}: invalid JSON ({exc})")
        return {}


def frontmatter(text: str) -> dict:
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}
    out = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            out[k.strip()] = v.strip()
    return out


def check_skill(skill_dir: Path) -> None:
    rel = skill_dir.relative_to(ROOT)
    md = skill_dir / "SKILL.md"
    check(md.is_file(), f"{rel}: SKILL.md missing")
    if not md.is_file():
        return
    fm = frontmatter(md.read_text())
    name, desc = fm.get("name", ""), fm.get("description", "")
    check(name == skill_dir.name, f"{rel}: name '{name}' must equal the folder name")
    check(bool(re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name)) and len(name) <= 64, f"{rel}: invalid skill name '{name}'")
    check(0 < len(desc) <= 1024, f"{rel}: description must be 1..1024 chars (is {len(desc)})")
    # Every relative path mentioned in backticks must exist, including references
    # into a sibling skill (`../<skill>/templates/...`).
    for f in skill_dir.rglob("*.md"):
        for ref in re.findall(r"`((?:\.\./[\w-]+/)?(?:references|templates)/[\w./-]+\.md)`", f.read_text(encoding="utf-8")):
            check((skill_dir / ref).is_file(), f"{f.relative_to(ROOT)}: broken reference '{ref}'")


def main() -> int:
    # 1. Claude Code plugin
    cc = ROOT / "claude-code"
    plugin = load_json(cc / ".claude-plugin" / "plugin.json")
    check(plugin.get("name") == build.NAME, "claude-code plugin.json: wrong name")
    market = load_json(ROOT / ".claude-plugin" / "marketplace.json")
    check(bool(market.get("plugins")) and market["plugins"][0].get("source") == "./claude-code",
          "marketplace.json: plugin source must be ./claude-code")
    hooks = load_json(cc / "hooks" / "hooks.json")
    check("SessionStart" in hooks.get("hooks", {}), "hooks.json: SessionStart hook missing")
    for d in sorted((cc / "skills").iterdir()):
        check_skill(d)

    # 2. The SessionStart command prints the router
    try:
        cmd = hooks["hooks"]["SessionStart"][0]["hooks"][0]["command"]
        env = dict(os.environ, CLAUDE_PLUGIN_ROOT=str(cc))
        res = subprocess.run(["sh", "-c", cmd], capture_output=True, text=True, env=env, timeout=10)
        check(res.returncode == 0 and res.stdout == (ROOT / "core" / "router.md").read_text(),
              "SessionStart command does not print the router")
    except Exception as exc:  # noqa: BLE001
        check(False, f"SessionStart command could not be run ({exc})")

    # 3. Kiro power
    kp = ROOT / "kiro" / "power"
    kplugin = load_json(kp / "plugin.json")
    for field in ("$schema", "name", "version", "description", "author", "keywords"):
        check(field in kplugin, f"kiro plugin.json: missing '{field}'")
    check(re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", kplugin.get("name", "")) is not None, "kiro plugin.json: name must be kebab-case")
    check(isinstance(kplugin.get("author"), dict) and "name" in kplugin.get("author", {}), "kiro plugin.json: author.name required")
    check(len(kplugin.get("keywords", [])) > 0, "kiro plugin.json: keywords empty")
    for d in sorted((kp / "skills").iterdir()):
        check_skill(d)
    steer = ROOT / "kiro" / "steering" / "dev-flow-router.md"
    check(steer.read_text().startswith("---\ninclusion: always\n---\n"),
          "kiro steering: 'inclusion: always' must be the first content")

    # 3b. License and owner
    lic = ROOT / "LICENSE"
    check(lic.is_file() and lic.read_text().startswith("MIT License"), "LICENSE: MIT license file missing")
    check(plugin.get("license") == "MIT" and kplugin.get("license") == "MIT", "plugin.json files must declare license MIT")
    check(plugin.get("author", {}).get("name") == build.OWNER and kplugin.get("author", {}).get("name") == build.OWNER,
          "author must match OWNER in build.py")

    # 4. Versions agree
    version = build.read_version()
    check(plugin.get("version") == version and kplugin.get("version") == version, "version mismatch with VERSION")

    # 4b. Eval cases: a prompt, at least one grader, and the fixture they scaffold
    for case in sorted(p.parent for p in (cc / "evals").glob("*/case.yaml")):
        rel = case.relative_to(ROOT)
        check((case / "prompt.md").is_file(), f"{rel}: prompt.md missing")
        check(any((case / "graders").glob("*.md")), f"{rel}: no graders")
        m = re.search(r"^\s*scaffold_script:\s*(\S+)\s*$", (case / "case.yaml").read_text(encoding="utf-8"), re.M)
        check(not m or (case / m.group(1)).is_file(), f"{rel}: scaffold script missing")

    # 5. Generated folders are in sync with core/ (eval results are local output)
    with tempfile.TemporaryDirectory() as tmp:
        build.build(Path(tmp))
        for sub in ("claude-code", "kiro", ".claude-plugin"):
            cmp = filecmp.dircmp(ROOT / sub, Path(tmp) / sub, ignore=filecmp.DEFAULT_IGNORES + ["results"])

            def walk(c, base=""):
                bad = c.left_only + c.right_only + c.diff_files
                for item in bad:
                    check(False, f"{sub}/{base}{item}: out of sync with core/ (run scripts/build.py)")
                for name, sd in c.subdirs.items():
                    walk(sd, f"{base}{name}/")
            walk(cmp)

    for e in errors:
        print("FAIL:", e)
    print(f"{checks} checks, {len(errors)} failed")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
