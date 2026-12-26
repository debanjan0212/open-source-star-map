#!/usr/bin/env python3
"""Fills the finder. Usage: find.py NEW_find.json
For each kind of work, asks GitHub for ready skills, MCP servers and full apps."""
import json, re, sys, math, datetime as dt
from collect import search, SKIP

BAD = re.compile(r"instapy|automated \w+ interactions|follower|brute|hack(?!athon)|spam|auto-?like|mass|bypass|cheat|steal|leak|crack|onlyfans|casino|betting|trading bot|deepfake|undress|keylog|phish|osint|unblock|downloader|captcha|exploit", re.I)
# id, words for skills and MCP, topics for full apps
WORK = [("social", "instagram|social media", "social-media instagram"), ("video", "youtube|video editing", "video-editing video-editor"), ("film", "film|screenplay", "filmmaking vfx blender"),
 ("music", "music|audio", "music-production daw"), ("photo", "image generation|photo", "photo-editing photography"), ("design", "design system|figma", "design-system ui-design"),
 ("write", "writing|blog", "writing markdown-editor"), ("code", "code review|testing", "developer-tools code-review"), ("ops", "kubernetes|devops", "devops sre monitoring"),
 ("security", "security audit|compliance", "security-tools devsecops"), ("data", "data analysis|sql", "data-analysis business-intelligence"), ("pm", "project management|jira", "project-management kanban"),
 ("b2b", "crm|sales", "crm erp"), ("shop", "ecommerce|shopify", "ecommerce headless-commerce"), ("market", "marketing|seo", "marketing-automation seo"), ("money", "accounting|finance", "accounting invoicing"),
 ("health", "health|fitness", "healthcare ehr fhir"), ("medicine", "drug discovery|biomedical", "drug-discovery bioinformatics"), ("space", "nasa|astronomy", "nasa astronomy satellite"),
 ("factory", "manufacturing|cad", "manufacturing cad plc"), ("robot", "robotics|arduino", "robotics iot"), ("home", "home assistant|smart home", "home-automation smart-home"),
 ("learn", "education|learning", "education e-learning"), ("job", "resume|job search", "resume interview-preparation"), ("law", "legal|contract", "legal legaltech"), ("travel", "travel|maps", "travel gis")]

# Well known apps that the searches above miss. Picked by hand, still counted fresh every day.
PICKS = dict(social="gitroomhq/postiz-app inovector/mixpost", video="obsproject/obs-studio mifi/lossless-cut KDE/kdenlive OpenShot/openshot-qt HandBrake/HandBrake SubtitleEdit/subtitleedit chidiwilliams/buzz ggml-org/whisper.cpp heygen-com/hyperframes",
 film="NatronGitHub/Natron", music="audacity/audacity LMMS/lmms musescore/MuseScore Ardour/ardour mixxxdj/mixxx jamiepine/voicebox ACE-Music/ACE-Music-V1-Flash",
 photo="darktable-org/darktable RawTherapee/RawTherapee upscayl/upscayl danielgatis/rembg immich-app/immich photoprism/photoprism Comfy-Org/ComfyUI", design="penpot/penpot excalidraw/excalidraw KDE/krita",
 write="Stirling-Tools/Stirling-PDF logseq/logseq AppFlowy-IO/AppFlowy languagetool-org/languagetool TryGhost/Ghost WordPress/WordPress LibreTranslate/LibreTranslate", code="anthropics/skills obra/superpowers thedotmack/claude-mem shanraisshan/claude-code-best-practice openai/codex google-gemini/gemini-cli ollama/ollama mudler/LocalAI farion1231/cc-switch headroomlabs-ai/headroom",
 ops="k3s-io/k3s argoproj/argo-cd velero-io/velero cloudnative-pg/cloudnative-pg chaos-mesh/chaos-mesh grafana/grafana prometheus/prometheus louislam/uptime-kuma restic/restic", security="keepassxreboot/keepassxc bitwarden/clients aquasecurity/trivy",
 data="metabase/metabase apache/superset nocodb/nocodb n8n-io/n8n jupyterlab/jupyterlab", pm="makeplane/plane opf/openproject kanboard/kanboard", b2b="twentyhq/twenty frappe/erpnext frappe/crm",
 shop="medusajs/medusa saleor/saleor woocommerce/woocommerce bagisto/bagisto opensourcepos/opensourcepos", market="coreyhaines31/marketingskills plausible/analytics knadh/listmonk mautic/mautic", money="invoiceninja/invoiceninja actualbudget/actual akaunting/akaunting firefly-iii/firefly-iii frappe/erpnext",
 health="wger-project/wger openemr/openemr mealie-recipes/mealie", space="Stellarium/stellarium", factory="FreeCAD/FreeCAD openscad/openscad prusa3d/PrusaSlicer", home="home-assistant/core jellyfin/jellyfin",
 learn="freeCodeCamp/freeCodeCamp ossu/computer-science EbookFoundation/free-programming-books codecrafters-io/build-your-own-x ankitects/anki moodle/moodle", job="career-ops-hq/career-ops yangshun/tech-interview-handbook nilbuild/developer-roadmap bregman-arie/devops-exercises",
 law="docusealco/docuseal documenso/documenso", travel="organicmaps/organicmaps seanmorley15/AdventureLog")

def kind(r):
    t = set(r["topics"]); s = f"{r['name']} {r['description'] or ''}".lower()
    if t & {"mcp", "mcp-server", "model-context-protocol"} or re.search(r"\bmcp\b", s): return "mcp"
    if t & {"claude-skills", "agent-skills", "claude-code-skills", "skills"} or re.search(r"\bskills?\b", s): return "skill"
    if "rules" in s or t & {"cursor-rules", "prompts", "prompt-engineering"}: return "rules"
    if re.search(r"awesome|curated|list of", s): return "list"
    if t & {"ai-agent", "ai-agents", "agent", "llm-agent"} or re.search(r"\bagents?\b", s): return "agent"
    return "app"

# On 26 December 2026 more than 80 fake pages for paid Windows software were in the list. Each had around 400 stars and no forks at all.
# Bought stars bring no forks. Real projects with this many stars have some.
def fake(r): return r["stargazers_count"] > 100 and r["forks_count"] * 200 < r["stargazers_count"]

def cut(t): return t if len(t) < 150 else t[:148].rsplit(" ", 1)[0].rstrip(" ,.;:-") + "…"

def uses(r):
    s = f"{r['full_name']} {r['description'] or ''} {' '.join(r['topics'])}".lower()
    return [k for k, p in (("claude", "claude"), ("codex", "codex|openai|chatgpt"), ("cursor", "cursor"), ("gemini", "gemini|antigravity")) if re.search(p, s)]

def main(new):
    today = dt.date.today(); pool = {}
    hand = {n.lower() for v in PICKS.values() for n in v.split()}
    for w, words, topics in WORK:
        q = [(f"{x} skill in:name,description,topics stars:>40", 30) for x in words.split("|")] + [(f"{x} mcp in:name,description,topics stars:>40", 30) for x in words.split("|")] + [(f"topic:{t} stars:>300", 40) for t in topics.split()] + ([(" ".join("repo:" + x for x in PICKS[w].split()), 30)] if w in PICKS else [])
        for s, n in q:
            for r in search(s, n):
                d = r["description"] or ""; txt = f"{r['full_name']} {d} {' '.join(r['topics'])}"
                if r["archived"] or r["fork"] or not d or SKIP.search(txt): continue
                picked = r["full_name"].lower() in hand
                if not picked and (BAD.search(txt) or fake(r)): continue
                if len(re.findall(r"[^\x00-\u024f\u2000-\u2bff]", d)) > len(d) * .15: continue  # the page speaks English first
                if (today - dt.date.fromisoformat(r["pushed_at"][:10])).days > 540: continue
                e = pool.setdefault(r["full_name"], dict(n=r["full_name"], s=r["stargazers_count"], p=r["pushed_at"][:10], l=(r["license"] or {}).get("spdx_id") or "", k=kind(r), u=uses(r), d=cut(re.sub(r"\s+", " ", re.sub(r"[\u2600-\u27bf\ufe0f\U0001f000-\U0001faff]|:\w+:", "", d)).strip()), t=" ".join(r["topics"][:8]), w=[]))
                if picked: e["h"] = 1
                if w not in e["w"]: e["w"].append(w)
        print(w, sum(w in e["w"] for e in pool.values()), flush=True)
    out = list(pool.values())
    # best first: liked, still cared for, and free to use
    for e in out: e["q"] = round(math.log10(e["s"] + 1) + (1 if (today - dt.date.fromisoformat(e["p"])).days < 60 else 0) + (.5 if e["l"] not in ("", "NOASSERTION") else 0), 2)
    out.sort(key=lambda e: -e["q"])
    for w, *_ in WORK: assert sum(w in e["w"] for e in out) >= 12, f"{w} looks too thin, not saving"
    json.dump(dict(at=today.isoformat(), r=out), open(new, "w"), ensure_ascii=False, separators=(",", ":")); print(len(out), "projects")
if __name__ == "__main__": main(sys.argv[1])
