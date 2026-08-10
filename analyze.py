#!/usr/bin/env python3
"""Project analysis: build a compact profile, ask local Ollama (lfm) for
summary + keep-private/public/archive recommendation. Cached on disk."""
import difflib, json, os, re, subprocess, time, urllib.request

WORK = "/home/raas/work"
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(BASE_DIR, "analyze_cache.json")
REPOS_CACHE = os.path.join(BASE_DIR, "user_repos_cache.json")
MODEL = "maternion/mai-ui:8b"
OLLAMA = "http://127.0.0.1:11434/api/chat"
SKIP_DIRS = {"node_modules", ".git", "dist", "build", "venv", ".venv", "__pycache__",
             ".cache", "target", "models", "model", "weights", ".next", ".nuxt", "vendor"}

def _load_cache():
    try:
        return json.load(open(CACHE))
    except Exception:
        return {}

def _save_cache(c):
    tmp = CACHE + ".tmp"
    json.dump(c, open(tmp, "w"), ensure_ascii=False)
    os.replace(tmp, CACHE)

def _git(rel, *args):
    r = subprocess.run(["git", "-C", os.path.join(WORK, rel), *args],
                       capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else ""

def _lang_stats(rel):
    counts = {}
    base = os.path.join(WORK, rel)
    for root, dirs, files in os.walk(base):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not d.startswith(".")]
        depth = root[len(base):].count(os.sep)
        if depth > 3:
            dirs[:] = []
            continue
        for f in files:
            if f.startswith(".") or os.path.getsize(os.path.join(root, f)) > 5_000_000:
                continue
            ext = os.path.splitext(f)[1].lower().lstrip(".") or "noext"
            counts[ext] = counts.get(ext, 0) + 1
    return sorted(counts.items(), key=lambda kv: -kv[1])[:10]

def build_profile(rel):
    base = os.path.join(WORK, rel)
    profile = {"path": rel}
    if not os.path.isdir(base):
        return {"error": "not found"}
    try:
        profile["total_mb"] = round(sum(os.path.getsize(os.path.join(base, f)) for f in os.listdir(base) if os.path.isfile(os.path.join(base, f))) / 1e6, 1)
    except Exception:
        pass
    # top-level entries (up to 40)
    try:
        entries = []
        for e in sorted(os.listdir(base)):
            full = os.path.join(base, e)
            try:
                sz = os.path.getsize(full) if os.path.isfile(full) else "dir"
            except Exception:
                sz = "?"
            entries.append(f"{e}{'/' if os.path.isdir(full) else ''} ({sz})")
        profile["entries"] = entries[:40]
    except Exception as e:
        profile["entries"] = [f"err:{e}"]
    # README
    readme = ""
    for name in ("README.md", "README", "readme.md", "Readme.md"):
        p = os.path.join(base, name)
        if os.path.isfile(p):
            readme = open(p, encoding="utf-8", errors="replace").read(1500)
            break
    profile["readme"] = readme
    # manifests
    for m in ("package.json", "pyproject.toml", "Cargo.toml", "requirements.txt", "go.mod", "docker-compose.yml"):
        p = os.path.join(base, m)
        if os.path.isfile(p):
            profile.setdefault("manifests", {})[m] = open(p, encoding="utf-8", errors="replace").read(600)
    profile["langs"] = _lang_stats(rel)
    log = _git(rel, "log", "--oneline", "-8")
    profile["git_log"] = log
    profile["remote"] = _git(rel, "remote", "get-url", "origin")
    profile["branch"] = _git(rel, "branch", "--show-current")
    return profile

def profile_text(p):
    lines = [f"پروژه: {p['path']}"]
    lines.append("فایل‌ها: " + ", ".join(str(e) for e in (p.get("entries") or [])[:15]))
    if p.get("readme"):
        lines.append(f"README: {p['readme'][:400]}")
    for m, c in (p.get("manifests") or {}).items():
        lines.append(f"{m}: {c[:200]}")
    if p.get("langs"):
        lines.append("زبان‌ها: " + ", ".join(f"{k} {v}" for k, v in p["langs"]))
    if p.get("git_log"):
        lines.append("کامیت‌های اخیر: " + p["git_log"].replace("\n", " / ")[:300])
    lines.append("گیت‌هاب: " + (p.get("remote") or "ندارد"))
    return "\n".join(lines)

def ask_model(profile, dupe=None):
    dupeline = ""
    if dupe:
        dupeline = (
            "\nتوجه: کاربر در گیت‌هاب خودش ریپویی با نام مشابه دارد: "
            f"{dupe['full_name']} — «{dupe['description']}». "
            "احتمالاً این پروژه همان است یا نسخه/تکرار آن است. "
            "به این شباهت در خلاصه اشاره کن و اگر واقعاً تکراری است نظر «آرشیو» بده.\n"
        )
    msg = (
        "مثال:\n"
        "پروژه: ابزار دانلود ویدیو یوتیوب\n"
        "خلاصه: این پروژه یک دانلودر یوتیوب با رابط وب است که از چند سرور رله استفاده می‌کند.\n"
        "نظر: پابلیک\n"
        "دلیل: ابزار مفید و عمومی است.\n\n"
        "حالا همین قالب را برای پروژه زیر بنویس:\n"
        + profile_text(profile) + dupeline + "\nخلاصه:"
    )
    body = json.dumps({"model": MODEL, "messages": [{"role": "user", "content": msg}],
                       "stream": False,
                       "options": {"num_predict": 260, "temperature": 0.3}}).encode()
    req = urllib.request.Request(OLLAMA, data=body, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as r:
        resp = json.load(r)
    text = (resp.get("message") or {}).get("content") or resp.get("response") or ""
    return parse_answer(text)

def _norm(s):
    return re.sub(r"[^a-z0-9]+", "", (s or "").lower())

SUFFIXES = ("take1", "take2", "take3", "v1", "v2", "v3", "panel", "app", "ui",
            "tool", "bot", "backend", "frontend", "project", "test", "final", "old", "copy")

def _suffix_strip(s):
    for suf in SUFFIXES:
        if s.endswith(suf) and len(s) > len(suf) + 1:
            return s[: -len(suf)]
    return s

def load_user_repos():
    """User's own GitHub repos: full_name / description. Cached 6h."""
    if os.path.exists(REPOS_CACHE) and time.time() - os.path.getmtime(REPOS_CACHE) < 6 * 3600:
        return json.load(open(REPOS_CACHE))
    token = ""
    tfile = os.path.join(BASE_DIR, ".gh_token")
    if os.path.exists(tfile):
        token = open(tfile).read().strip()
    if not token:
        return []  # offline mode: no dupe detection
    req = urllib.request.Request(
        "https://api.github.com/user/repos?per_page=100&affiliation=owner&sort=full_name",
        headers={"Authorization": "token " + token, "User-Agent": "works-auditor",
                 "Accept": "application/vnd.github+json"})
    last = None
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                data = json.load(r)
            break
        except Exception as e:
            last = e
            time.sleep(2)
    else:
        # network/auth trouble: fall back to stale cache if any
        if os.path.exists(REPOS_CACHE):
            return json.load(open(REPOS_CACHE))
        return []
    out = [{"full_name": d["full_name"], "description": d.get("description") or "",
            "pushed_at": d.get("pushed_at") or ""} for d in data]
    tmp = REPOS_CACHE + ".tmp"
    json.dump(out, open(tmp, "w"), ensure_ascii=False)
    os.replace(tmp, REPOS_CACHE)
    return out

def find_dupe(rel, skip_full_name=None):
    """Does the user already own a GitHub repo that looks like this one?
    Exact name, suffix-stripped equality, containment, or fuzzy ratio."""
    n = _norm(os.path.basename(rel.rstrip("/")))
    if not n:
        return None
    skip = _norm((skip_full_name or "").split("/")[-1])
    best = None
    for r in load_user_repos():
        rname = r["full_name"].split("/")[-1]
        rn = _norm(rname)
        if not rn or rn == skip:
            continue
        if rn == n:
            score = 1.0
        elif n == _suffix_strip(rn) or rn == _suffix_strip(n):
            score = 0.85
        elif (n in rn or rn in n) and min(len(n), len(rn)) >= 4:
            score = 0.7
        else:
            score = difflib.SequenceMatcher(None, n, rn).ratio()
        if score >= 0.65 and (best is None or score > best["score"]):
            best = {"full_name": r["full_name"], "score": round(score, 2),
                    "description": r["description"], "pushed_at": r["pushed_at"]}
    return best

def parse_answer(text):
    summary = ""
    verdict = "خصوصی"
    reason = ""
    m = re.search(r"خلاصه:\s*(.*?)(?=نظر:)", text, re.S)
    if m:
        summary = m.group(1).strip()
        # model sometimes re-echoes the label inline ("... خلاصه: ...")
        idx = summary.find("خلاصه:")
        if idx != -1:
            summary = summary[idx + len("خلاصه:"):].lstrip(": ").strip()
    m = re.search(r"نظر:\s*([^\n]+)", text)
    if m:
        v = m.group(1).strip()
        if re.search(r"پابلیک|عمومی|public", v, re.I):
            verdict = "پابلیک"
        elif re.search(r"آرشیو|حذف|پاک", v):
            verdict = "آرشیو"
        else:
            verdict = "خصوصی"
    else:
        # fallback: verdict word anywhere in the answer
        if re.search(r"پابلیک|عمومی", text, re.I):
            verdict = "پابلیک"
        elif re.search(r"آرشیو", text):
            verdict = "آرشیو"
    m = re.search(r"دلیل:\s*(.*)", text, re.S)
    if m:
        reason = m.group(1).strip()
    if not summary:
        # first 3 sentences of whatever the model said
        sents = re.split(r"[.\n،]", text)
        summary = " ".join(s.strip() for s in sents if s.strip())[:400]
    return {"summary": summary or "—", "verdict": verdict, "reason": reason or "—", "raw_len": len(text)}

def analyze(rel, refresh=False):
    cache = _load_cache()
    if not refresh and rel in cache:
        return cache[rel]
    profile = build_profile(rel)
    if "error" in profile:
        return {"error": profile["error"]}
    skip = None
    m = re.search(r"github\.com[:/]([^/]+)/([^/]+?)(?:\.git)?$", profile.get("remote") or "")
    if m:
        skip = f"{m.group(1)}/{m.group(2)}"
    dupe = find_dupe(rel, skip_full_name=skip)
    try:
        result = ask_model(profile, dupe)
    except Exception as e:
        return {"error": f"ollama: {e}"}
    result.update({"path": rel, "profile": profile, "ts": int(time.time())})
    result["dupe"] = dupe
    cache[rel] = result
    _save_cache(cache)
    return result

if __name__ == "__main__":
    import sys
    rel = sys.argv[1]
    out = analyze(rel, refresh="--refresh" in sys.argv)
    print(json.dumps({k: v for k, v in out.items() if k != "profile"}, ensure_ascii=False, indent=1))