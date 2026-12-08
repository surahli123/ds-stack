#!/usr/bin/env python3
"""Turn a checkout into one ablation condition by editing text only, then prove only text changed.

    python3 eval/ablation/make_condition.py A|B|C --root <checkout>

A  the full current text: ds-mode's SKILL.md and references, ds-verify's SKILL.md, the root note.
B  domain-only: A minus the process text (ds-mode's Method and References sections, the reference
   files, ds-verify's SKILL.md). The tool contract (Queries, Checks, Readout) stays.
C  minimal root: no skill text at all; the root note only names the tools.

Code, tools, fixtures and the prompt are identical in every condition. The script refuses if any
changed path is not a .md file. Exit code: 0 done, 1 refused, 3 usage error.
"""

import argparse
import os
import re
import subprocess
import sys

C_NOTE = ("Tools are in .claude/skills/ds-mode/tools (query.py runs and logs SQL; verify_readout.py checks a "
          "readout), .claude/skills/ds-mode/checks (run.py --list) and .claude/skills/ds-verify/tools "
          "(ds_verify.py). Each has --help.\n")
PROCESS_SECTIONS = ("Method", "References")


def drop_sections(text, names):
    for name in names:
        text = re.sub(rf"^## {re.escape(name)}\n.*?(?=^## |\Z)", "", text, flags=re.M | re.S)
    return text.rstrip() + "\n"


def remove(root, rel):
    path = os.path.join(root, rel)
    if os.path.isdir(path):
        for name in sorted(os.listdir(path)):
            os.remove(os.path.join(path, name))
        os.rmdir(path)
    elif os.path.exists(path):
        os.remove(path)


def apply(condition, root):
    skill = os.path.join(root, "skills", "ds-mode", "SKILL.md")
    if condition == "A":
        return
    remove(root, "skills/ds-mode/references")
    remove(root, "skills/ds-verify/SKILL.md")
    if condition == "B":
        with open(skill, encoding="utf-8") as handle:
            text = handle.read()
        with open(skill, "w", encoding="utf-8") as handle:
            handle.write(drop_sections(text, PROCESS_SECTIONS))
    else:
        remove(root, "skills/ds-mode/SKILL.md")
        with open(os.path.join(root, "eval", "arm_notes", "full.md"), "w", encoding="utf-8") as handle:
            handle.write(C_NOTE)


def changed_paths(root):
    out = subprocess.run(["git", "-C", root, "status", "--porcelain"], capture_output=True, text=True, check=True)
    return [line[3:] for line in out.stdout.splitlines()]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("condition", choices=("A", "B", "C"))
    parser.add_argument("--root", required=True)
    args = parser.parse_args(argv)
    if changed_paths(args.root):
        print("make_condition: refused. The checkout has uncommitted changes.", file=sys.stderr)
        return 1
    apply(args.condition, args.root)
    code = [p for p in changed_paths(args.root) if not p.rstrip("/").endswith(".md") and not p.endswith("/")]
    if code:
        print(f"make_condition: refused. Non-text paths changed: {code}", file=sys.stderr)
        return 1
    print(f"condition {args.condition}: {len(changed_paths(args.root))} text path(s) changed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
