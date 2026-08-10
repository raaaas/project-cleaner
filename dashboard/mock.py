#!/usr/bin/env python3
"""Mock dataset for the demo board — 100% FAKE sample projects (no real user data).
Used by demobuild.py (→ demo.html) and mock_server.py (→ /analyze)."""

MOCK = [
    # --- own (demo-user) public ---
    {"path": "work/todo-list-app", "zone": "work", "total": 157286400, "git_size": 36700160, "hidden_other": 0, "visible": 120586240, "gh_status": "github", "gh": {"full_name": "demo-user/todo-list-app", "owner": "demo-user", "private": False, "pushed_at": "2026-07-22T10:12:00Z", "description": "Minimalist todo list with offline sync", "html_url": "https://github.com/demo-user/todo-list-app"}, "is_mine": True, "visibility": "public"},
    {"path": "work/weather-dashboard", "zone": "work", "total": 629145600, "git_size": 104857600, "hidden_other": 0, "visible": 524288000, "gh_status": "github", "gh": {"full_name": "demo-user/weather-dashboard", "owner": "demo-user", "private": False, "pushed_at": "2026-08-01T15:40:00Z", "description": "Realtime weather dashboard with radar maps", "html_url": "https://github.com/demo-user/weather-dashboard"}, "is_mine": True, "visibility": "public"},
    {"path": "work/blog-engine", "zone": "work", "total": 92274688, "git_size": 20971520, "hidden_other": 0, "visible": 71303168, "gh_status": "github", "gh": {"full_name": "demo-user/blog-engine", "owner": "demo-user", "private": False, "pushed_at": "2026-05-14T09:00:00Z", "description": "Markdown blog engine, zero build step", "html_url": "https://github.com/demo-user/blog-engine"}, "is_mine": True, "visibility": "public"},
    # --- own (demo-user) private ---
    {"path": "work/inventory-manager", "zone": "work", "total": 251658240, "git_size": 73400320, "hidden_other": 41943040, "visible": 136314880, "gh_status": "github", "gh": {"full_name": "demo-user/inventory-manager", "owner": "demo-user", "private": True, "pushed_at": "2026-06-30T18:22:00Z", "description": "Warehouse inventory & barcode tracking", "html_url": "https://github.com/demo-user/inventory-manager"}, "is_mine": True, "visibility": "private"},
    {"path": "work/crypto-price-tracker", "zone": "work", "total": 188743680, "git_size": 62914560, "hidden_other": 10485760, "visible": 115343360, "gh_status": "github", "gh": {"full_name": "demo-user/crypto-price-tracker", "owner": "demo-user", "private": True, "pushed_at": "2026-04-11T12:00:00Z", "description": "Portfolio & price alerts for crypto", "html_url": "https://github.com/demo-user/crypto-price-tracker"}, "is_mine": True, "visibility": "private"},
    # --- other's public (famous real repos, clearly not the user's) ---
    {"path": "work/gen/Fooocus", "zone": "work", "total": 13573775360, "git_size": 107374182, "hidden_other": 13002342400, "visible": 464519168, "gh_status": "github", "gh": {"full_name": "lllyasviel/Fooocus", "owner": "lllyasviel", "private": False, "pushed_at": "2026-07-10T08:00:00Z", "description": "Focus on prompting and generating", "html_url": "https://github.com/lllyasviel/Fooocus"}, "is_mine": False, "visibility": "public"},
    {"path": "work/chat/lobe-chat", "zone": "work", "total": 2202009600, "git_size": 524288000, "hidden_other": 1459617792, "visible": 218103808, "gh_status": "github", "gh": {"full_name": "lobehub/lobe-chat", "owner": "lobehub", "private": False, "pushed_at": "2026-08-02T07:00:00Z", "description": "An open-source, modern-design AI chat framework", "html_url": "https://github.com/lobehub/lobe-chat"}, "is_mine": False, "visibility": "public"},
    {"path": "work/pentest/sqlmap-dev", "zone": "work", "total": 125829120, "git_size": 52428800, "hidden_other": 0, "visible": 73400320, "gh_status": "github", "gh": {"full_name": "sqlmapproject/sqlmap", "owner": "sqlmapproject", "private": False, "pushed_at": "2026-07-28T20:00:00Z", "description": "Automatic SQL injection and database takeover tool", "html_url": "https://github.com/sqlmapproject/sqlmap"}, "is_mine": False, "visibility": "public"},
    {"path": "work/proxy/warp-plus", "zone": "work", "total": 83886080, "git_size": 31457280, "hidden_other": 0, "visible": 52428800, "gh_status": "github", "gh": {"full_name": "alireza0/warp-plus", "owner": "alireza0", "private": False, "pushed_at": "2026-03-19T14:00:00Z", "description": "WARP+ psiphon tunnel", "html_url": "https://github.com/alireza0/warp-plus"}, "is_mine": False, "visibility": "public"},
    {"path": "work/anal/MobSF", "zone": "work", "total": 1862270976, "git_size": 209715200, "hidden_other": 1258291200, "visible": 394264576, "gh_status": "github", "gh": {"full_name": "MobSF/Mobile-Security-Framework-MobSF", "owner": "MobSF", "private": False, "pushed_at": "2026-06-22T11:30:00Z", "description": "Mobile app security testing framework", "html_url": "https://github.com/MobSF/Mobile-Security-Framework-MobSF"}, "is_mine": False, "visibility": "public"},
    # --- no GitHub (candidates to push) ---
    {"path": "work/video/image-classifier", "zone": "work", "total": 5776572416, "git_size": 31457280, "hidden_other": 5452595200, "visible": 291503104, "gh_status": "no_remote", "gh": None, "is_mine": None, "visibility": None},
    {"path": "work/agents/resume-builder", "zone": "work", "total": 2752512000, "git_size": 157286400, "hidden_other": 734003200, "visible": 1861222400, "gh_status": "no_remote", "gh": None, "is_mine": None, "visibility": None},
    {"path": "work/agents/story-generator", "zone": "work", "total": 2663383040, "git_size": 94371840, "hidden_other": 1660944384, "visible": 908066816, "gh_status": "no_remote", "gh": None, "is_mine": None, "visibility": None},
    {"path": "work/api-gateway-example", "zone": "work", "total": 2595225600, "git_size": 73400320, "hidden_other": 2097152000, "visible": 424673280, "gh_status": "no_remote", "gh": None, "is_mine": None, "visibility": None},
    {"path": "work/ecommerce-starter", "zone": "work", "total": 2097152000, "git_size": 115343360, "hidden_other": 1468006400, "visible": 513802240, "gh_status": "no_remote", "gh": None, "is_mine": None, "visibility": None},
    {"path": "work/chat/chat-app-demo", "zone": "work", "total": 829423616, "git_size": 146800640, "hidden_other": 503316480, "visible": 179306496, "gh_status": "no_remote", "gh": None, "is_mine": None, "visibility": None},
    {"path": "work/n8n/email-campaign-tool", "zone": "work", "total": 146800640, "git_size": 62914560, "hidden_other": 0, "visible": 83886080, "gh_status": "no_remote", "gh": None, "is_mine": None, "visibility": None},
    # --- gone / renamed ---
    {"path": "work/notes/legacy-notes-app", "zone": "work", "total": 62914560, "git_size": 31457280, "hidden_other": 0, "visible": 31457280, "gh_status": "github_gone", "gh": None, "is_mine": None, "visibility": None},
    {"path": "work/test/mp3-converter-test", "zone": "work", "total": 46137344, "git_size": 20971520, "hidden_other": 0, "visible": 25165824, "gh_status": "github_gone", "gh": None, "is_mine": None, "visibility": None},
]

# path -> canned /analyze response (mimics what the local model would return)
CANNED = {
    "work/weather-dashboard": {
        "summary": "این پروژه یک داشبورد آب‌وهوا با نقشه رادار لحظه‌ای است؛ داده را از چند سرویس عمومی می‌گیرد و روی نقشه تعاملی نمایش می‌دهد.",
        "verdict": "پابلیک",
        "reason": "ابزار مفید و عمومی است؛ کد تمیز دارد و می‌تواند برای بقیه نمونه خوبی باشد.",
        "dupe": {"full_name": "demo-user/weather-widget", "score": 0.74,
                 "description": "ساده‌ترین ویجت آب‌وهوا برای سایدبار"},
    },
    "work/chat/chat-app-demo": {
        "summary": "اپ چت نمونه با بک‌اند Go و فرانت Vue — مدیریت اتاق‌ها، پیام‌های بلادرنگ و فایل.",
        "verdict": "خصوصی",
        "reason": "کد تجاری/مشتری‌محور است و شامل توکن‌ها و ساختارهایی است که نباید عمومی شود.",
        "dupe": {"full_name": "demo-user/chat-widget", "score": 0.66,
                 "description": "ویجت چت قابل‌جاسازی"},
    },
    "work/agents/resume-builder": {
        "summary": "این پروژه یک پلتفرم رزومه‌ساز است؛ رزومه آپلود می‌شود، مهارت‌ها استخراج و قالب‌بندی خروجی می‌گیرد. بک‌اند Go و فرانت Vue.",
        "verdict": "خصوصی",
        "reason": "شامل ایده‌ها و داده‌های آزمایشی است؛ هنوز برای انتشار عمومی آماده نیست.",
        "dupe": None,
    },
    "work/n8n/email-campaign-tool": {
        "summary": "یک نود سفارشی n8n برای ارسال کمپین ایمیل با قالب‌بندی ساده و اتصال به چند سرویس ایمیل.",
        "verdict": "پابلیک",
        "reason": "نودهای n8n جامعه کاربری فعال دارند و این نمونه ساده و مستند است.",
        "dupe": None,
    },
}

FALLBACK = {
    "summary": "این پروژه یک ابزار توسعه‌ای نمونه است که ساختارش از README و فایل‌های اصلی قابل تشخیص است؛ پیش از انتشار، مستندات کامل شود.",
    "verdict": "خصوصی",
    "reason": "خروجی مدل برای این دمو تنظیم نشده؛ در نسخه واقعی مدل محلی تحلیل می‌کند.",
    "dupe": None,
}