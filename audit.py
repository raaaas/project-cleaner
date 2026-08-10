#!/usr/bin/env python3
"""Audit a workspace: git repo sizes + GitHub status -> projects.json

Config (env):
  PC_WORK       workspace root to scan (default: current dir)
  PC_OUT        output dir for projects.json (default: <work>/audit)
  GITHUB_TOKEN  GitHub token for API checks (optional; repos are checked
                against the public API anonymously otherwise)
"""
import json, os, re, subprocess, sys, time, urllib.request

WORK = os.environ.get("PC_WORK", os.getcwd())
OUTDIR = os.environ.get("PC_OUT", os.path.join(WORK, "audit"))
SIZES = os.path.join(OUTDIR, "sizes.tsv")
OUT = os.path.join(OUTDIR, "projects.json")
TOKEN = os.environ.get("GITHUB_TOKEN", "")

# --- sizes ---
sizes = {}
for line in open(SIZES):
    parts = line.rstrip("\n").split("\t")
    if len(parts) != 4:
        continue
    path, total, gsize, hid = parts
    sizes[path] = {"total": int(total), "git": int(gsize), "hidden": int(hid)}

def du_bytes(p):
    try:
        return int(subprocess.run(["du", "-sb", p], capture_output=True, text=True).stdout.split("\t")[0])
    except Exception:
        return 0

def get_remote(path):
    r = subprocess.run(["git", "-C", os.path.join(WORK, path), "remote", "get-url", "origin"],
                       capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else ""

GH_RE = re.compile(r"^(?:https?://|git@)[^/]*github\.com[:/]([^/]+)/([^/]+?)(?:\.git)?$")

def api_get(url):
    req = urllib.request.Request(url, headers={"Authorization": "token " + TOKEN,
                                               "User-Agent": "hermes-audit"})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=25) as resp:
                return resp.status, json.load(resp)
        except urllib.error.HTTPError as e:
            if e.code in (404, 403, 451):
                return e.code, None
            time.sleep(2)
        except Exception:
            time.sleep(2)
    return 0, None

def list_repos():
    cmd = ["find", WORK, "-maxdepth", "3", "(",
           "-name", "node_modules", "-o", "-name", "vendor", "-o", "-name", ".cache",
           "-o", "-name", "dist", "-o", "-name", "target", "-o", "-name", "__pycache__",
           "-o", "-name", ".venv", "-o", "-name", "venv", ")",
           "-prune", "-o", "-name", ".git", "-type", "d", "-print"]
    out = subprocess.run(cmd, capture_output=True, text=True).stdout
    return [p[:-5] for p in out.splitlines() if p.endswith("/.git")]

repos = []
missing_sizes = 0
for rel in list_repos():
    info = {"path": rel, "zone": rel.split("/")[0]}
    s = sizes.get(rel)
    if s is None:
        missing_sizes += 1
        s = {"total": du_bytes(os.path.join(WORK, rel)),
             "git": du_bytes(os.path.join(WORK, rel, ".git")),
             "hidden": 0}
    info["total"] = s["total"]
    info["git_size"] = s["git"]
    info["hidden_other"] = max(0, s["hidden"] - s["git"])
    info["visible"] = max(0, s["total"] - s["hidden"])
    remote = get_remote(rel)
    info["remote"] = remote
    m = GH_RE.match(remote)
    info["gh"] = None
    info["gh_status"] = "no_remote"
    if m:
        owner, repo = m.group(1), m.group(2)
        code, data = api_get(f"https://api.github.com/repos/{owner}/{repo}")
        if code == 200:
            info["gh"] = {"full_name": data["full_name"], "owner": data["owner"]["login"],
                          "private": data["private"], "fork": data["fork"],
                          "pushed_at": data.get("pushed_at", ""), "size_kb": data.get("size", 0),
                          "description": (data.get("description") or "")[:100],
                          "html_url": data["html_url"]}
            info["gh_status"] = "github"
        elif code == 404:
            info["gh_status"] = "github_gone"
        else:
            info["gh_status"] = f"gh_error_{code}"
    elif remote:
        info["gh_status"] = "other_remote"
    repos.append(info)
    print(f"[{info['gh_status']:>12}] {rel}", flush=True)

for r in repos:
    gh = r.get("gh")
    if gh:
        r["is_mine"] = gh["owner"] == os.environ.get("PC_GITHUB_LOGIN", "")
        r["visibility"] = "private" if gh["private"] else "public"
    else:
        r["is_mine"] = None
        r["visibility"] = None

repos.sort(key=lambda r: -r["total"])
json.dump({"login": os.environ.get("PC_GITHUB_LOGIN", ""), "repos": repos, "missing_sizes": missing_sizes},
          open(OUT, "w"), indent=1, ensure_ascii=False)
print(f"\nWrote {OUT}: {len(repos)} repos, {missing_sizes} missing sizes")
