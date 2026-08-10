# 🧹 Project Cleaner

Find old projects, see which ones are missing from GitHub, decide what to do
with each one — keep, push to GitHub (private/public), or delete — from one
visual board. Decisions save to `decisions.json` and a second pass executes
them for you.

![demo](assets/demo.png)

> A single-purpose companion tool: **audit → decide → execute**. Built for a
> messy `~/work` folder with years of abandoned repos, forks, and one-off
> experiments nobody remembers.

---

## Why

Local dev folders accumulate. Years of projects pile up with no GitHub backup,
half of them are forks or copies of other people's repos, and most are huge
(`node_modules`, datasets, build artifacts). Before you can safely clean up
you need to know, for every project:

- what is it? (name, size, git repo, branch)
- does it already exist on GitHub? (yours or someone else's)
- is it online as-is, or would pushing it be a **doppelganger** of a repo that
  is already public?

Project Cleaner answers exactly those questions and turns them into a decision
board where the cleanup plan lives.

## Features

- **Scan** a workspace and list every git repo, largest first (total size,
  `.git` size, hidden-file size).
- **GitHub check** — per repo: is it a remote of yours? a fork of someone
  else's? or missing from GitHub entirely (a push candidate)?
- **Doppelganger guard** — fuzzy-matches local projects against your public
  GitHub repos to warn "this might already be online" before you push.
- **AI digests (optional)** — local Ollama model writes a one-line Persian
  summary per repo and gives a verdict: keep / push / archive. Cached, offline.
- **Decision board (dark UI)** — filter, sort, mark each project
  `keep | push private | push public | archive | delete`. One click saves the
  whole plan to `decisions.json`.
- **Executable plan** — the saved JSON is the contract: run a follow-up pass
  that pushes what you marked and deletes what you marked (when you tell it to).

## Quickstart

```bash
# 1. scan a workspace (any folder with git repos)
export GITHUB_TOKEN=ghp_xxx            # optional, but makes checks accurate
cd ~/works
python3 project-cleaner/audit.py       # -> audit/projects.json

# 2. serve the board (localhost:8890)
python3 project-cleaner/server.py      # -> http://127.0.0.1:8890/

# 3. decide, then save — decisions.json lands in audit/
# 4. (optional) AI digests:
python3 project-cleaner/analyze.py
```

Environment:

| var | default | meaning |
|---|---|---|
| `PC_WORK` | cwd | workspace root to scan |
| `PC_OUT` | `<work>/audit` | where `projects.json` / `decisions.json` live |
| `PC_GITHUB_LOGIN` | — | your GitHub login (used to mark repos as yours) |
| `GITHUB_TOKEN` | — | GitHub API token (read-only checks) |
| `OLLAMA_URL` | `http://127.0.0.1:11434` | local model endpoint for digests |

## Try it without scanning (demo board)

```bash
cd dashboard
python3 demobuild.py          # builds demo.html from mock data
python3 mock_server.py        # http://localhost:8892/demo.html
```

The demo ships 19 fake projects in every state (own public, own private, forks,
no-GitHub, missing) and canned AI responses — no scan, no token, no Ollama.

## File layout

```
audit.py          scan + GitHub check -> projects.json
analyze.py        Ollama digest + verdict + cache  (optional)
server.py         HTTP service: board + /save + /analyze
make_html.py      inject projects.json into template.html
template.html     the dark decision board (single file)
dashboard/        self-contained demo (mock data + demo server)
```

## Privacy

- Your real `projects.json`, `decisions.json`, caches and tokens are never
  written into this repo.
- Repository `.gitignore` covers them; the demo board uses **fake data only**.
- `GITHUB_TOKEN` is read from the environment, never from a file in the repo.

## License

MIT

---

# 🧹 پروژه کلینر (Project Cleaner)

ابزاری تک‌منظوره برای تمیزکاری پوشه‌های کاری شلوغ:

**اسکن کن → تصمیم بگیر → اجرا کن.**

## مشکل

پوشه‌ی `~/works` یا `~/work` بعد از چند سال پر می‌شود از پروژه‌های قدیمی؛ نصفشان
فورک یا کپی پروژه‌های دیگران است، نصف دیگر هم پشتیبان گیت‌هاب ندارند و
بزرگ‌هایشان چند گیگ است (node_modules، دیتاست، خروجی بیلد). قبل از اینکه بشود
با خیال راحت پاکشان کرد باید برای هر پروژه بدانی:

- چیست؟ (اسم، سایز، ریپو، برنچ)
- الان روی گیت‌هاب هست یا نه؟ (مال خودت یا مال دیگری)
- اگر پوش کنم تکراریِ یک ریپوی عمومی از آب در نمی‌آید؟

پروژه کلینر دقیقاً به این سؤال‌ها جواب می‌دهد و خروجی را به یک **برد تصمیم‌گیری**
تبدیل می‌کند که پلن تمیزکاری روی آن ساخته می‌شود.

## امکانات

- **اسکن** پوشه‌ی کاری و لیست همه‌ی ریپوهای گیت، بزرگ‌ترین اول (سایز کل، سایز
  `.git`، سایز فایل‌های مخفی)
- **چک گیت‌هاب** برای هر پروژه: ریپوی خودت؟ فورکِ دیگری؟ یا اصلاً روی گیت‌هاب
  نیست (کاندیدای پوش)؟
- **گارد داپل‌گنگر** — تطبیق فازی پروژه‌های محلی با ریپوهای عمومی خودت تا قبل
  از پوش، هشدار بدهد «این شاید همین الان آنلاین است»
- **خلاصه‌ی هوشمند (اختیاری)** — مدل محلی Ollama برای هر پروژه یک خط خلاصه‌ی
  فارسی و رأی «نگه دار / پوش کن / آرشیو» می‌دهد (کش می‌شود، آفلاین)
- **برد تصمیم‌گیری (دارک‌مود)** — فیلتر و مرتب‌سازی، برای هر پروژه:
  `نگه دار | پوش خصوصی | پوش عمومی | آرشیو | حذف`. با یک کلیک کل پلن در
  `decisions.json` ذخیره می‌شود.
- **پلن قابل اجرا** — همان JSON قرارداد است؛ پاس دوم هرچه را علامت زده‌ای پوش
  می‌دهد و حذف می‌کند (وقتی خودت بگویی).

## شروع سریع

```bash
export GITHUB_TOKEN=ghp_xxx      # اختیاری ولی چک‌ها را دقیق می‌کند
cd ~/works
python3 project-cleaner/audit.py      # -> audit/projects.json
python3 project-cleaner/server.py     # -> http://127.0.0.1:8890/

# (اختیاری) خلاصه‌ی هوشمند:
python3 project-cleaner/analyze.py
```

| متغیر | پیش‌فرض | کار |
|---|---|---|
| `PC_WORK` | پوشه‌ی فعلی | ریشه‌ی اسکن |
| `PC_OUT` | `<work>/audit` | محل `projects.json` / `decisions.json` |
| `PC_GITHUB_LOGIN` | — | یوزرنیم گیت‌هاب خودت (برای علامت‌زدن پروژه‌های خودی) |
| `GITHUB_TOKEN` | — | توکن گیت‌هاب (فقط خواندن) |
| `OLLAMA_URL` | `http://127.0.0.1:11434` | مدل محلی برای خلاصه‌ها |

## امتحان بدون اسکن (برد دمو)

```bash
cd dashboard
python3 demobuild.py          # ساخت demo.html از داده‌ی جعلی
python3 mock_server.py        # http://localhost:8892/demo.html
```

دمو با ۱۹ پروژه‌ی کاملاً جعلی در همه‌ی حالت‌ها (خودیِ عمومی، خودیِ خصوصی،
فورک، بی‌گیت‌هاب، گم‌شده) و پاسخ‌های هوشمند از پیش‌تعیین‌شده می‌آید — بدون
اسکن، بدون توکن، بدون Ollama.

## حریم خصوصی

- فایل‌های واقعی (`projects.json`، `decisions.json`، کش‌ها، توکن‌ها) هرگز داخل
  این ریپو نمی‌آیند.
- `.gitignore` همه‌شان را می‌پوشاند؛ برد دمو فقط **داده‌ی جعلی** دارد.
- `GITHUB_TOKEN` فقط از environment خوانده می‌شود، نه از هیچ فایلی داخل ریپو.

## مجوز

MIT