#!/usr/bin/env python3
"""Tree-only verification: git trees recursive, count SKILL.md. One API call per repo."""
import json, subprocess, sys

GH = "/home/hatch/workspace/custom-connectors/custom.github/bin/gh_api.py"

REPOS = """erkamyaman/rust-anything main
shanraisshan/claude-code-best-practice main
zubair-trabzada/geo-seo-claude main
anthropics/knowledge-work-plugins main
ericosiu/ai-marketing-skills main
hugohe3/ppt-master main
mukul975/Anthropic-Cybersecurity-Skills main
EL4CTEO/fast-anything main
EL4CTEO/blender-skills main
Ryze-AI-Adgent/marketing-engineering-skills main
erkamyaman/unslop-anything main
wondelai/skills main
nexu-io/opengame main
h4ckf0r0day/obscura main
JimLiu/open-artifact main
Sunghwan0112/spritecast main""".splitlines()

def api(path):
    r = subprocess.run(["python3", GH, "GET", path], capture_output=True, text=True, timeout=90)
    try:
        return json.loads(r.stdout)
    except Exception:
        return {"status": -1, "body": {"error": r.stdout[:300] + r.stderr[:300]}}

def main():
    for line in REPOS:
        full, branch = line.split()
        d = api(f"/repos/{full}/git/trees/{branch}?recursive=1")
        b = d.get("body", {})
        if d.get("status") != 200:
            print(json.dumps({"repo": full, "tree_ok": False, "status": d.get("status"),
                              "msg": str(b.get("message", b))[:120]}, ensure_ascii=False))
            continue
        paths = [t["path"] for t in b.get("tree", []) if t.get("type") == "blob"]
        skills = [p for p in paths if p.endswith("/SKILL.md") or p == "SKILL.md"]
        print(json.dumps({"repo": full, "tree_ok": True, "truncated": b.get("truncated"),
                          "skill_md_count": len(skills), "skill_paths": skills[:40]},
                         ensure_ascii=False))
        sys.stdout.flush()

if __name__ == "__main__":
    main()
