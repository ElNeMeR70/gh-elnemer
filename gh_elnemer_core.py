#!/usr/bin/env python3
"""Core zero-dependency engine for the `gh-elnemer` GitHub CLI extension."""
import os, re, sys, json, time, random


def mint_uuidv7() -> str:
    ms = int(time.time() * 1000)
    hex_ms = f"{ms:012x}"
    h = lambda n: "".join(random.choice("0123456789abcdef") for _ in range(n))
    return f"{hex_ms[:8]}-{hex_ms[8:12]}-7{h(3)}-8{h(3)}-{h(12)}"


def audit_repo_dir(path: str = ".") -> dict:
    checks = {
        "README.md": os.path.exists(os.path.join(path, "README.md")),
        "LICENSE": os.path.exists(os.path.join(path, "LICENSE")),
        "SECURITY.md": os.path.exists(os.path.join(path, "SECURITY.md")),
        ".gitignore": os.path.exists(os.path.join(path, ".gitignore")),
        "ci_workflows": os.path.isdir(os.path.join(path, ".github", "workflows")),
    }
    score = sum(20 for ok in checks.values() if ok)
    return {"path": os.path.abspath(path), "readiness_score": score, "checks": checks}


def validate_pr_title(title: str) -> dict:
    ok = bool(re.match(r"^(feat|fix|docs|style|refactor|perf|test|build|ci|chore|revert)(\([a-z0-9._-]+\))?!?: .{3,72}$", title.strip()))
    return {"title": title, "valid": ok}


def run_cli(argv=None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    cmd = args[0] if args else "help"
    if cmd == "audit":
        target = args[1] if len(args) > 1 else "."
        print(json.dumps(audit_repo_dir(target), indent=2))
        return 0
    if cmd == "pr-title":
        t = " ".join(args[1:])
        res = validate_pr_title(t)
        print(json.dumps(res, indent=2))
        return 0 if res["valid"] else 1
    if cmd == "uuidv7":
        n = int(args[1]) if len(args) > 1 else 5
        for _ in range(max(1, min(50, n))):
            print(mint_uuidv7())
        return 0
    if cmd == "studio":
        print("🌐 ElNeMeR 250-Tool Live DevTools Studio: https://tools.elnemer-ai.com/dev/")
        return 0
    print("gh-elnemer v1.0.0 — Official GitHub CLI Developer Extension")
    print("Commands:\n  gh elnemer audit [dir]\n  gh elnemer pr-title '<title>'\n  gh elnemer uuidv7 [n]\n  gh elnemer studio")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_cli())
