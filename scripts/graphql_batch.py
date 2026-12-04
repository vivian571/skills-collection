#!/usr/bin/env python3
"""Batch repo metadata via one GitHub GraphQL request. Prints compact JSON per repo."""
import json, subprocess, sys

GH = "/home/hatch/workspace/custom-connectors/custom.github/bin/gh_api.py"

CANDIDATES = """Berger2012/claude-game-skills-roblox-gta6
BaixuanZhu/skills
lageyun/web-deploy
zszdsze/metro-anything
guaikei/xhs-engine
Jakeschincariol/card-skill
prj-vaillancourt/career-evidence
Ryze-AI-Adgent/marketing-engineering-skills
kaweraw/Raw-Organize
data-x-api/skills
eprouveze/claude-skills
solanabr/ai-kit
jsconu/pmo-skills
lodebar2026/BibleSkill
deeflect/cloudflare-prod-audit
NineUPFLOW/skillmesh
geokao/resources
Sunghwan0112/spritecast
vadiole/skills
fabulousxuan/promptvault
Jzrmanzano/panelready
JimLiu/open-artifact
GauravAlbal/agent-skills
activeing123/mcptoon
dcc-mcp/dcc-ai-openai-image
yhyhlqzj-spec/agent-playbook
isatimur/catalog-md
gnawbit/tabretake
laweit-lxy/optics-agent-skills
dcc-mcp/dcc-ai-tripo3d
nexu-io/opengame
floohubAI/worklog
AlexjComeau/marmalade
erkamyaman/rust-anything
shanraisshan/claude-code-best-practice
sickn33/antigravity-awesome-skills
zubair-trabzada/geo-seo-claude
ericosiu/ai-marketing-skills
anthropics/knowledge-work-plugins
kelano86/reverse-video
KehanLiu/anim-slides
KylonAI/self-driving-crm
Ohmframe/abaqus-ai-skills
beginwithu/agent-skills
JamesDimachkie/make-the-film
erkamyaman/unslop-anything
EL4CTEO/fast-anything
EL4CTEO/blender-skills
kubai087/kubai-icons
h4ckf0r0day/obscura
mukul975/Anthropic-Cybersecurity-Skills
wondelai/skills
hugohe3/ppt-master
orca-zhang/filens
ffroliva/gflow-cli""".splitlines()

def main():
    parts = []
    for i, full in enumerate(CANDIDATES):
        owner, name = full.split("/", 1)
        parts.append(
            f'r{i}: repository(owner: "{owner}", name: "{name}") {{ '
            f'nameWithOwner stargazerCount pushedAt '
            f'licenseInfo {{ spdxId }} defaultBranchRef {{ name }} '
            f'description }}'
        )
    query = "query { " + " ".join(parts) + " }"
    payload = json.dumps({"query": query})
    r = subprocess.run(["python3", GH, "POST", "/graphql", "--data", payload],
                       capture_output=True, text=True, timeout=120)
    try:
        d = json.loads(r.stdout)
    except Exception:
        print(json.dumps({"error": "bad json", "out": r.stdout[:500], "err": r.stderr[:500]}, ensure_ascii=False))
        return
    body = d.get("body", {})
    if d.get("status") != 200:
        print(json.dumps({"status": d.get("status"), "body": body}, ensure_ascii=False)[:2000])
        return
    data = body.get("data", {})
    for i, full in enumerate(CANDIDATES):
        repo = data.get(f"r{i}")
        if repo is None:
            print(json.dumps({"repo": full, "ok": False, "msg": "null (not found?)"}, ensure_ascii=False))
            continue
        lic = repo.get("licenseInfo") or {}
        print(json.dumps({"repo": repo["nameWithOwner"], "ok": True,
                          "stars": repo.get("stargazerCount"),
                          "license": lic.get("spdxId"),
                          "pushed": (repo.get("pushedAt") or "")[:10],
                          "branch": (repo.get("defaultBranchRef") or {}).get("name"),
                          "desc": (repo.get("description") or "")[:160]}, ensure_ascii=False))

if __name__ == "__main__":
    main()
