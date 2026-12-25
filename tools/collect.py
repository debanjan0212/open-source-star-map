#!/usr/bin/env python3
"""Counts what is taking off on GitHub. Usage: collect.py OLD_data.json|- NEW_data.json
Reads GitHub search + public READMEs. No keys, no extra packages."""
import json, os, re, sys, time, subprocess, datetime as dt
from concurrent.futures import ThreadPoolExecutor

IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
now = dt.datetime.now(IST); today = now.date()
ago = lambda n: (today - dt.timedelta(days=n)).isoformat()

# Kept off a page that gets shown on reels: cracks, jailbreaks, adult tools.
SKIP = re.compile(r"uncensored|jailbreak|破甲|破限|nsfw|18\+|activation-scripts|permasign|fairplay|crack|ssl by ?pass|pentest|f-ck|free-model|pojia|no claude", re.I)
DR = """velero-io/velero karmada-io/karmada argoproj/argo-cd cloudnative-pg/cloudnative-pg opentofu/opentofu
 rook/rook longhorn/longhorn submariner-io/submariner rancher/rancher rancher/fleet rancher/rke2 k3s-io/k3s okd-project/okd
 open-cluster-management-io/ocm crossplane/crossplane kubernetes-sigs/external-dns backube/volsync chaos-mesh/chaos-mesh
 litmuschaos/litmus cilium/cilium minio/minio seaweedfs/seaweedfs restic/restic kubernetes/kubernetes helm/helm""".split()
KITS = """anthropics/skills obra/superpowers thedotmack/claude-mem shanraisshan/claude-code-best-practice ComposioHQ/awesome-claude-skills
 openai/codex google-gemini/gemini-cli sickn33/agentic-awesome-skills farion1231/cc-switch ollama/ollama rtk-ai/rtk headroomlabs-ai/headroom
 cheaper-inference/OmniRoute mudler/LocalAI obsproject/obs-studio mifi/lossless-cut KDE/kdenlive heygen-com/hyperframes ggml-org/whisper.cpp
 audacity/audacity LMMS/lmms musescore/MuseScore ACE-Music/ACE-Music-V1-Flash jamiepine/voicebox career-ops-hq/career-ops
 yangshun/tech-interview-handbook nilbuild/developer-roadmap bregman-arie/devops-exercises invoiceninja/invoiceninja penpot/penpot
 coreyhaines31/marketingskills Stirling-Tools/Stirling-PDF n8n-io/n8n twentyhq/twenty medusajs/medusa plausible/analytics
 freeCodeCamp/freeCodeCamp EbookFoundation/free-programming-books codecrafters-io/build-your-own-x ossu/computer-science
 darktable-org/darktable RawTherapee/RawTherapee immich-app/immich Comfy-Org/ComfyUI""".split()
MAKERS = "microsoft google openai anthropics vercel huggingface langchain-ai deepseek-ai kubernetes hashicorp apache sindresorhus NousResearch".split()

def curl(url, *a):
    # In GitHub Actions the runner's own short-lived token gives a higher limit. It goes in through stdin, never on the command line.
    tok = os.environ.get("GITHUB_TOKEN") if url.startswith("https://api.github.com/") else None
    return subprocess.run(["curl", "-sSL", "-m", "25", *(["-K", "-"] if tok else []), *a, url], capture_output=True, text=True,
                          input=f'header = "Authorization: Bearer {tok}"' if tok else "").stdout

def search(q, n):
    for wait in (3, 20, 60):
        out = curl("https://api.github.com/search/repositories", "-G", "--data-urlencode", f"q={q}",
                   "-d", "sort=stars", "-d", "order=desc", "-d", f"per_page={n}")
        try: d = json.loads(out)
        except ValueError: d = {}
        if "items" in d: time.sleep(2.2); return d["items"]
        time.sleep(wait)
    raise SystemExit(f"GitHub search failed for {q!r}: {out[:200]}")  # better no update than a half page

CITIES = "Bengaluru,London,New York,São Paulo,Pune,Hyderabad,Delhi,Chennai,Beijing,San Francisco,Mumbai,Paris,Toronto,Shanghai,Berlin,Seattle,Seoul,Tokyo,Istanbul,Singapore,Kolkata,Buenos Aires,Madrid,Sydney,Jakarta,Lagos,Nairobi,Cairo,Dubai,Mexico City".split(",")
ALSO = {"Bengaluru": ["Bangalore"], "New York": ["NYC"]}  # GitHub reads several location: terms as OR

def people(q):
    for wait in (3, 30, 61):
        out = curl("https://api.github.com/search/users", "-G", "--data-urlencode", f"q={q}", "-d", "per_page=1")
        try: d = json.loads(out)
        except ValueError: d = {}
        if "total_count" in d: time.sleep(2.2); return d["total_count"]
        time.sleep(wait)
    return None  # keep the older number for that city

def group(r, tags):
    if r["full_name"] in DR: return "dr"
    if "new" in tags: return "new"
    t = set(r["topics"]); text = f"{r['name']} {r['description'] or ''}".lower()
    if tags & {"agents", "mcp"} or re.search(r"\bagent|\bmcp\b|^skills\b", text): return "agents"
    if "llm" in tags or t & {"llm", "machine-learning", "deep-learning", "ai", "pytorch"}: return "ai"
    if "k8s" in tags or t & {"devops", "docker", "linux", "monitoring", "self-hosted"}: return "infra"
    if re.search(r"awesome|book|course|learn|interview|roadmap|tutorial|curated|list of|algorithms|primer", text): return "learn"
    return "dev"

def main(old_path, new_path):
    old = {} if old_path == "-" else json.load(open(old_path))
    pool = {}
    for tag, q, n in [("top", "stars:>50000", 100), ("new", f"created:>{ago(30)}", 60), ("agents", "topic:ai-agents stars:>5000", 50),
                      ("mcp", "topic:mcp stars:>5000", 40), ("llm", "topic:llm stars:>20000", 40), ("k8s", "topic:kubernetes stars:>10000", 40),
                      ("dr", " ".join("repo:" + x for x in DR[:13]), 30), ("dr", " ".join("repo:" + x for x in DR[13:]), 30)] + [("kit", " ".join("repo:" + x for x in KITS[i:i + 12]), 30) for i in range(0, len(KITS), 12)]:
        for r in search(q, n):
            if SKIP.search(f"{r['full_name']} {r['description'] or ''}"): continue
            pool.setdefault(r["full_name"], (r, set()))[1].add(tag)
    old_h = {r["n"]: r.get("h", []) for r in old.get("repos", [])}
    repos = []
    for n, (r, tags) in pool.items():
        age = max(1, (today - dt.date.fromisoformat(r["created_at"][:10])).days)
        h = [x for x in old_h.get(n, []) if x[0] != today.isoformat()] + [[today.isoformat(), r["stargazers_count"]]]
        repos.append(dict(n=n, s=r["stargazers_count"], g=group(r, tags), l=r["language"], c=r["created_at"][:10], p=r["pushed_at"][:10],
                          f=r["forks_count"], a=r["archived"], lic=(r["license"] or {}).get("spdx_id"), t=r["topics"][:12],
                          d=(r["description"] or "").strip()[:180], v=round(r["stargazers_count"] / age), h=h[-30:]))
    repos.sort(key=lambda r: -r["s"])

    # Links: A -> B when A's own README links to B's GitHub page.
    names = {r["n"].lower(): r["n"] for r in repos}
    def links(r):
        if r["g"] == "learn": return []  # list-type repos link to everything, says nothing
        md = curl(f"https://raw.githubusercontent.com/{r['n']}/HEAD/README.md", "-f")
        hits = {m.lower().removesuffix(".git") for m in re.findall(r"github\.com/([\w.-]+/[\w.-]+)", md)}
        return [[r["n"], names[h]] for h in hits if h in names and names[h] != r["n"]]
    with ThreadPoolExecutor(12) as ex: edges = sorted(e for es in ex.map(links, repos) for e in es)

    makers = []
    for m in MAKERS:
        items = search(f"user:{m} fork:false", 100)
        if items: makers.append(dict(n=m, s=sum(i["stargazers_count"] for i in items), k=len(items), top=items[0]["name"], ts=items[0]["stargazers_count"]))
    makers.sort(key=lambda m: -m["s"])
    cities = dict(old.get("cities", {}))
    for c in CITIES:
        q = " ".join(f'location:"{x}"' for x in [c] + ALSO.get(c, [])) + " type:user"
        n, new = people(q), people(f"{q} created:>={today.year}-01-01")
        if n and new is not None: cities[c] = dict(n=n, new=new, at=today.isoformat())
    out = dict(at=now.isoformat(timespec="minutes"), repos=repos, edges=edges, makers=makers, say=old.get("say", {}), cities=cities)  # say: plain one-liners, written by hand
    assert len(repos) > 150 and edges and len(makers) > 8, "looks too thin, not saving"
    json.dump(out, open(new_path, "w"), ensure_ascii=False, separators=(",", ":"))
    print(len(repos), "repos", len(edges), "links", len(makers), "makers")

if __name__ == "__main__": main(*sys.argv[1:3])
