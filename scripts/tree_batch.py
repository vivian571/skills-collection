#!/usr/bin/env python3
"""Tree-only verification: git trees recursive, count SKILL.md. One API call per repo."""
import json, subprocess, sys

GH = "/home/hatch/workspace/custom-connectors/custom.github/bin/gh_api.py"

REPOS = """kubai087/kubai-icons master
ffroliva/gflow-cli develop
oso95/scroll-world main
AgriciDaniel/claude-blog main
e2e-inc/e2e main
JamesDimachkie/make-the-film main
activeing123/mcptoon main
solanabr/ai-kit main
KehanLiu/anim-slides main
AlexjComeau/marmalade main
gnawbit/tabretake main
orca-zhang/filens main
kelano86/reverse-video main
Ohmframe/abaqus-ai-skills main
KylonAI/self-driving-crm main
Jakeschincariol/card-skill main
beginwithu/agent-skills main
laweit-lxy/optics-agent-skills main""".splitlines()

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
