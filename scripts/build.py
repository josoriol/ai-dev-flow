#!/usr/bin/env python3
"""Generate the Claude Code plugin and the Kiro power from core/.

core/ is the single source of truth. Never edit claude-code/ or kiro/ by hand:
run `python3 scripts/build.py` and commit the result.

Usage: python3 scripts/build.py [--out DIR]
"""
import argparse
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CORE = ROOT / "core"

NAME = "ai-dev-flow"
MARKETPLACE_NAME = "ai-dev-flow-marketplace"
OWNER = "@josoriol"
LICENSE = "MIT"
DESCRIPTION = (
    "Integrated development flow for AI-assisted work: triage, clarifying questions, "
    "plan proposal, team guidelines, pattern documentation and a verification guide."
)

# Kiro activates a power from these keywords (English, Catalan, Spanish).
KIRO_KEYWORDS = [
    "feature", "funcionalitat", "funcionalidad",
    "implement", "implementar", "implementa",
    "bug", "bugfix", "fix", "arreglar", "arregla", "corregir", "corrige",
    "refactor", "refactoritzar", "refactorizar",
    "endpoint", "new screen", "nova pantalla", "nueva pantalla",
    "implementation plan", "pla d'implementacio", "plan de implementacion",
    "test guide", "guia de proves", "guia de pruebas",
    "verification guide", "root cause", "causa arrel", "causa raiz",
    "new pattern", "nou patro", "nuevo patron", "architecture decision",
    "bootstrap docs", "document the project", "documenta el projecte", "documenta el proyecto",
    "project documentation", "documentacio del projecte", "documentacion del proyecto",
    "comprehension review", "revisio de comprensio", "revision de comprension",
    "review pending changes", "revisa els canvis", "revisa los cambios", "before push", "abans de pujar", "antes de subir",
]


def read_version() -> str:
    return (ROOT / "VERSION").read_text(encoding="utf-8").strip()


def write_json(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")


def copy_skills(dest: Path) -> None:
    shutil.copytree(CORE / "skills", dest / "skills")


def copy_evals(dest: Path) -> None:
    """Copy core/evals cases into the plugin, adding each case's shared fixture.

    `claude plugin eval` only accepts a scaffold_script inside the case folder, so
    the fixture named in case.yaml is copied from core/evals/fixtures/ into it.
    """
    src = CORE / "evals"
    shutil.copytree(src, dest / "evals", ignore=shutil.ignore_patterns("fixtures", "results"))
    for case_yaml in (dest / "evals").glob("*/case.yaml"):
        m = re.search(r"^\s*scaffold_script:\s*(\S+)\s*$", case_yaml.read_text(encoding="utf-8"), re.M)
        if m and not (case_yaml.parent / m.group(1)).exists():
            shutil.copyfile(src / "fixtures" / m.group(1), case_yaml.parent / m.group(1))


def build(out: Path) -> None:
    version = read_version()
    router = (CORE / "router.md").read_text(encoding="utf-8")

    for sub in ("claude-code", "kiro"):
        target = out / sub
        if target.exists():
            shutil.rmtree(target)

    # ---- Claude Code plugin -------------------------------------------------
    cc = out / "claude-code"
    write_json(cc / ".claude-plugin" / "plugin.json", {
        "name": NAME,
        "version": version,
        "description": DESCRIPTION,
        "author": {"name": OWNER},
        "license": LICENSE,
        "keywords": ["workflow", "planning", "clean-code", "documentation"],
    })
    copy_skills(cc)
    copy_evals(cc)
    # Always-on router, injected at session start (and again after compaction).
    (cc / "hooks").mkdir(parents=True)
    (cc / "hooks" / "router.md").write_text(router, encoding="utf-8", newline="\n")
    write_json(cc / "hooks" / "hooks.json", {
        "hooks": {
            "SessionStart": [{
                "matcher": "startup|resume|clear|compact",
                "hooks": [{
                    "type": "command",
                    "command": 'cat "${CLAUDE_PLUGIN_ROOT}/hooks/router.md"',
                    "timeout": 10,
                }],
            }]
        }
    })
    # Marketplace descriptor at the repository root, so the team can install with
    # `/plugin marketplace add <repo>`.
    write_json(out / ".claude-plugin" / "marketplace.json", {
        "name": MARKETPLACE_NAME,
        "owner": {"name": OWNER},
        "description": "Team plugins for AI-assisted development with Claude Code.",
        "plugins": [{
            "name": NAME,
            "source": "./claude-code",
            "description": DESCRIPTION,
        }],
    })

    # ---- Kiro power (Agent Plugins format) ----------------------------------
    kiro_power = out / "kiro" / "power"
    write_json(kiro_power / "plugin.json", {
        "$schema": "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
        "name": NAME,
        "version": version,
        "description": DESCRIPTION,
        "author": {"name": OWNER},
        "license": LICENSE,
        "keywords": KIRO_KEYWORDS,
    })
    copy_skills(kiro_power)
    # Always-on router as workspace steering. The front matter must be the very
    # first content of the file.
    steering = out / "kiro" / "steering"
    steering.mkdir(parents=True)
    (steering / "dev-flow-router.md").write_text("---\ninclusion: always\n---\n\n" + router, encoding="utf-8", newline="\n")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT, help="output root (default: repository root)")
    args = parser.parse_args()
    build(args.out.resolve())
    print(f"Built {NAME} {read_version()} into {args.out.resolve()}")


if __name__ == "__main__":
    main()
