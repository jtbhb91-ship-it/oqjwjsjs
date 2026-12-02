# ================================================
# ELKING SEIF
# Telegram: t.me/V_1001_V
# Website : ELKING_HA
# ================================================
import logging
import json
import os
import time
import asyncio
import threading
import requests
import html
import aiohttp
import random
from enum import Enum
from datetime import datetime
from typing import Optional, List, Dict, Any, Union
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes

# ELKING SEIF| t.me/V_1001_V| ELKING_HA

# ==========================================
# ⚙️ الإعدادات الأساسية
# ==========================================
BOT_TOKEN = "9269288185:AAGsSHwXMVfm7wyTJdYKty4-hncLJMW0No4"
OWNER_ID = 8792926691
DEV_ACCOUNT_URL = "https://t.me/V_1001_V"

BOT_LINK = "https://t.me/Kirio_JD_Bot"
BOT_USERNAME = "@Kirio_JD_Bot"

DEV_CHANNEL_URL = "https://t.me/ELKING_HA"
DEV_CHANNEL_USERNAME = "@ELKING_HA"
PROOF_CHANNEL_URL = "https://t.me/V_16666"
PROOF_CHANNEL_USERNAME = "@V_16666"

OTP_CHANNEL_URL = "https://t.me/OTP_NN"
OTP_CHANNEL_USERNAME = "@OTP_NN"
OTP_CHANNEL_DISPLAY = "trust elking"

WELCOME_GIF = "https://t.me/ELKING_HA"
TIMEOUT = 20

# ==========================================
# 💰 نظام الرصيد (VIP) — Backward Compatible
# ==========================================
PRICE_PER_PACK   = 15
CREDITS_PER_PACK = 3
PAYMENT_NUMBER   = "01104215244"
PAYMENT_NAME     = "seif"

# ELKING SEIF| t.me/V_1001_V| ELKING_HA

# ==========================================
# 💎 باقات VIP المتعددة
# ==========================================
PACKAGES = {
    "p1": {"credits": 3,  "price": 15,  "label": "3 عمليات",  "badge": "🥉"},
    "p2": {"credits": 6,  "price": 30,  "label": "6 عمليات",  "badge": "🥈"},
    "p3": {"credits": 9,  "price": 45,  "label": "9 عمليات",  "badge": "🥉"},
    "p4": {"credits": 12, "price": 60,  "label": "12 عملية", "badge": "🥇"},
    "p5": {"credits": 15, "price": 75,  "label": "15 عملية", "badge": "💎"},
    "p6": {"credits": 18, "price": 90,  "label": "18 عملية", "badge": "👑"},
    "p7": {"credits": 22, "price": 100, "label": "22 عملية", "badge": "🔥"},
}
DEFAULT_PACKAGE = "p1"

def get_package(pid):
    return PACKAGES.get(pid, PACKAGES[DEFAULT_PACKAGE])

# ELKING SEIF| t.me/V_1001_V| ELKING_HA

# ==========================================
# 🏫 أنواع المدارس — منصة Qureo
# ==========================================
SCHOOL_TYPES = {
    "technical":     {"label": "ثانوي فني",  "badge": "⚙️", "icon": "gear"},
    "general":       {"label": "عام",         "badge": "🏫", "icon": "school"},
    "baccalaureate": {"label": "بكالوريا",    "badge": "🎓", "icon": "grad_cap"},
    "languages":     {"label": "لغات",        "badge": "🌐", "icon": "globe"},
    "industrial":    {"label": "صناعة",       "badge": "🏭", "icon": "factory"},
    "commercial":    {"label": "تجارة",       "badge": "💼", "icon": "briefcase"},
    "agriculture":   {"label": "زراعة",       "badge": "🌾", "icon": "plant"},
    "hotel":         {"label": "ثانوي فندقي", "badge": "🏨", "icon": "hotel"},
    "azhar":         {"label": "الأزهر",      "badge": "🕌", "icon": "mosque"},
}

GRADES = {
    "g1": {"label": "أولى ثانوي",  "badge": "1️⃣"},
    "g2": {"label": "تانية ثانوي", "badge": "2️⃣"},
}

# المواد لكل مدرسة وصف — (keyword, label, platform)
# platform: "js" | "python" | "spx"
QUREO_SUBJECTS = {
    "technical": {
        "g1": [("javascript", "JavaScript", "js")],
        "g2": [("javascript", "JavaScript", "js"), ("python", "Python", "python"), ("spx", "الثقافة المالية", "spx")],
    },
    "general": {
        "g1": [("javascript", "JavaScript", "js")],
        "g2": [("javascript", "JavaScript", "js"), ("python", "Python", "python"), ("spx", "الثقافة المالية", "spx")],
    },
    "baccalaureate": {
        "g1": [("javascript", "JavaScript", "js")],
        "g2": [("javascript", "JavaScript", "js"), ("python", "Python", "python"), ("spx", "الثقافة المالية", "spx")],
    },
    "languages": {
        "g1": [("javascript", "JavaScript", "js")],
        "g2": [("javascript", "JavaScript", "js"), ("python", "Python", "python"), ("spx", "الثقافة المالية", "spx")],
    },
    "industrial": {
        "g1": [("javascript", "JavaScript", "js")],
        "g2": [("javascript", "JavaScript", "js"), ("python", "Python", "python"), ("spx", "الثقافة المالية", "spx")],
    },
    "commercial": {
        "g1": [("javascript", "JavaScript", "js")],
        "g2": [("javascript", "JavaScript", "js"), ("python", "Python", "python"), ("spx", "الثقافة المالية", "spx")],
    },
    "agriculture": {
        "g1": [("javascript", "JavaScript", "js")],
        "g2": [("javascript", "JavaScript", "js"), ("python", "Python", "python"), ("spx", "الثقافة المالية", "spx")],
    },
    "hotel": {
        "g1": [("javascript", "JavaScript", "js")],
        "g2": [("javascript", "JavaScript", "js"), ("python", "Python", "python"), ("spx", "الثقافة المالية", "spx")],
    },
    "azhar": {
        "g1": [("javascript", "JavaScript", "js")],
        "g2": [("javascript", "JavaScript", "js"), ("python", "Python", "python")],
    },
}

# ELKING SEIF| t.me/V_1001_V| ELKING_HA

logging.basicConfig(format="%(asctime)s - %(levelname)s - %(message)s", level=logging.INFO)
logger = logging.getLogger(__name__)

USERS = {}
DB_FILE = "users_db.json"

# ==========================================
# 🎨 إيموجي مميز (Premium)
# ==========================================
E = {
    "crown": "5217822164362739968", "diamond": "5427168083074628963",
    "fire": "5424972470023104089", "star": "5438496463044752972",
    "sparkles": "5325547803936572038", "rocket": "5456140674028019486",
    "check": "5206607081334906820", "cross": "5210952531676504517",
    "warning": "5447644880824181073", "money": "5409048419211682843",
    "chart": "5231200819986047254", "clock": "5386367538735104399",
    "gift": "5461151367559141950", "trophy": "5440539497383087970",
    "key": "5296369303661067030", "eyes": "5210956306952758910",
    "smile": "5461117441612462242", "flash": "5456140674028019486",
    "speech": "5443038326535759644", "up": "5449683594425410231",
    "down": "5447183459602669338", "trash": "5445267414562389170",
    "lock": "5296369303661067030", "refresh": "5375338737028841420",
    "info": "5334544901428229844", "shield": "5251203410396458957",
    "link": "5271604874419647061", "pin": "5397782960512444700",
    "medal1": "5440539497383087970", "medal2": "5447203607294265305",
    "medal3": "5453902265922376865", "plus": "5397916757333654639",
    "cal": "5413879192267805083", "bulb": "5422439311196834318",
    "home": "5416041192905265756", "siren": "5395695537687123235",
    "party": "5461151367559141950", "book": "5443038326535759644",
    # إضافات — إيموجي المدارس
    "guide": "5456140674028019486", "warning_alert": "5447644880824181073",
    "card": "5409048419211682843", "shield_check": "5251203410396458957",
    "phone": "5271604874419647061", "bulb2": "5422439311196834318",
    "list": "5443038326535759644",
    "gear": "5449683594425410231", "school": "5416041192905265756",
    "grad_cap": "5440539497383087970", "globe": "5443038326535759644",
    "factory": "5456140674028019486", "briefcase": "5409048419211682843",
    "plant": "5443038326535759644", "hotel": "5416041192905265756",
    "mosque": "5251203410396458957",
}
F = {
    "crown": "👑", "diamond": "💎", "fire": "🔥", "star": "⭐",
    "sparkles": "✨", "rocket": "🚀", "check": "✅", "cross": "❌",
    "warning": "⚠️", "money": "💰", "chart": "📊", "clock": "⏳",
    "gift": "🎁", "trophy": "🏆", "key": "🔑", "eyes": "👀",
    "smile": "🙂", "flash": "⚡", "speech": "💬", "up": "🔼",
    "down": "🔽", "trash": "🗑", "lock": "🔒", "refresh": "🔄",
    "info": "ℹ️", "shield": "🛡", "link": "🔗", "pin": "📌",
    "medal1": "🥇", "medal2": "🥈", "medal3": "🥉", "plus": "➕",
    "cal": "🗓", "bulb": "💡", "home": "🏠", "siren": "🚨",
    "party": "🎉", "book": "📚",
    # إضافات
    "guide": "📘", "warning_alert": "⚠️", "card": "💳",
    "shield_check": "🛡", "phone": "📞", "bulb2": "💡", "list": "📋",
    "gear": "⚙️", "school": "🏫", "grad_cap": "🎓", "globe": "🌐",
    "factory": "🏭", "briefcase": "💼", "plant": "🌾",
    "hotel": "🏨", "mosque": "🕌",
}

def ce(k):
    return f'<tg-emoji emoji-id="{E[k]}">{F[k]}</tg-emoji>'

# ELKING SEIF| t.me/V_1001_V| ELKING_HA

# ==========================================
# 💾 قاعدة البيانات
# ==========================================
def load_db():
    try:
        if os.path.exists(DB_FILE):
            with open(DB_FILE, "r", encoding="utf-8") as f:
                d = json.load(f)
                d.setdefault("users", [])
                d.setdefault("success", 0)
                d.setdefault("failed", 0)
                d.setdefault("banned", {})
                d.setdefault("total_seconds", 0)
                d.setdefault("credits", {})
                d.setdefault("pending_payments", {})
                d.setdefault("payment_logs", [])
                d.setdefault("solve_logs", [])
                return d
    except: pass
    return {
        "users": [], "success": 0, "failed": 0, "banned": {},
        "total_seconds": 0, "credits": {},
        "pending_payments": {}, "payment_logs": [],
        "solve_logs": []
    }

def save_db(d):
    try:
        with open(DB_FILE, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
    except: pass

DB = load_db()

def safe_json(response):
    try: return response.json()
    except Exception: return None

def mask_id(uid):
    uid = str(uid)
    if len(uid) <= 5: return uid
    if len(uid) <= 9: return uid[:3] + "*" * (len(uid) - 5) + uid[-2:]
    return uid[:3] + "*" * (len(uid) - 7) + uid[-4:]

def fmt_duration(seconds):
    seconds = int(seconds)
    if seconds < 60: return f"{seconds} ثانية"
    m, s = divmod(seconds, 60)
    if m < 60: return f"{m} دقيقة و {s} ثانية"
    h, m = divmod(m, 60)
    return f"{h} ساعة و {m} دقيقة"

# ELKING SEIF| t.me/V_1001_V| ELKING_HA

# ==========================================
# 💳 دوال الرصيد
# ==========================================
def get_credits(user_id) -> int:
    return int(DB.get("credits", {}).get(str(user_id), 0))

def add_credits(user_id, count=CREDITS_PER_PACK):
    uid = str(user_id)
    DB["credits"][uid] = DB["credits"].get(uid, 0) + count
    save_db(DB)

def use_credit(user_id) -> bool:
    uid = str(user_id)
    current = DB["credits"].get(uid, 0)
    if current <= 0: return False
    DB["credits"][uid] = current - 1
    save_db(DB)
    return True

def remove_credits(user_id, count):
    uid = str(user_id)
    cur = DB["credits"].get(uid, 0)
    new = max(0, cur - count)
    DB["credits"][uid] = new
    save_db(DB)
    return cur, new

def create_payment_request(user_id, sender_name, sender_number, screenshot_file_id, package_id="p1"):
    uid = str(user_id)
    pkg = get_package(package_id)
    DB["pending_payments"][uid] = {
        "amount": pkg["price"],
        "credits": pkg["credits"],
        "package_id": package_id,
        "sender_name": sender_name,
        "sender_number": sender_number,
        "screenshot": screenshot_file_id,
        "created_at": time.time(),
        "status": "pending"
    }
    save_db(DB)

def confirm_payment(user_id) -> bool:
    uid = str(user_id)
    pending = DB["pending_payments"].get(uid)
    if not pending: return False
    add_credits(uid, pending.get("credits", CREDITS_PER_PACK))
    DB["payment_logs"].append({
        "user_id": uid,
        "amount": pending["amount"],
        "credits": pending.get("credits", CREDITS_PER_PACK),
        "package_id": pending.get("package_id", "p1"),
        "sender_name": pending.get("sender_name", ""),
        "sender_number": pending.get("sender_number", ""),
        "confirmed_at": time.time()
    })
    del DB["pending_payments"][uid]
    save_db(DB)
    return True

def reject_payment(user_id) -> bool:
    uid = str(user_id)
    if uid in DB["pending_payments"]:
        del DB["pending_payments"][uid]
        save_db(DB)
        return True
    return False

# ELKING SEIF| t.me/V_1001_V| ELKING_HA

# ==========================================
# 📊 إحصائيات متقدمة
# ==========================================
def get_stats():
    now = time.time()
    today = now - (now % 86400)
    week = now - (7 * 86400)
    month = now - (30 * 86400)
    logs = DB.get("payment_logs", [])
    t = [l for l in logs if l.get("confirmed_at", 0) >= today]
    w = [l for l in logs if l.get("confirmed_at", 0) >= week]
    m = [l for l in logs if l.get("confirmed_at", 0) >= month]
    return {
        "total_users": len(DB.get("users", [])),
        "banned": len(DB.get("banned", {})),
        "pending": len(DB.get("pending_payments", {})),
        "success": DB.get("success", 0),
        "failed": DB.get("failed", 0),
        "seconds": DB.get("total_seconds", 0),
        "rev_total": sum(l["amount"] for l in logs),
        "rev_today": sum(l["amount"] for l in t),
        "rev_week": sum(l["amount"] for l in w),
        "rev_month": sum(l["amount"] for l in m),
        "sales_total": len(logs),
        "sales_today": len(t),
        "sales_week": len(w),
        "sales_month": len(m),
        "credits_total": sum(DB.get("credits", {}).values()),
        "users_with_credits": len([u for u in DB.get("credits", {}) if DB["credits"][u] > 0]),
    }

# ELKING SEIF| t.me/V_1001_V| ELKING_HA

# ==========================================
# 💬 الاقتباسات
# ==========================================
QUOTES = [
    "🌟 النجاح ليس صدفة، بل نتيجة جهد وإصرار.",
    "🚀 لا تقف عند حدود ما تعرفه، بل ابحث عن ما تجهله.",
    "💡 كل خبير كان مبتدئاً يوماً ما.",
    "🎯 الطريق إلى القمة يبدأ بخطوة واحدة.",
    "📚 التعليم هو أقوى سلاح يمكنك استخدامه لتغيير العالم.",
    "🔥 النجاح يحتاج إلى عزيمة، لا حظاً.",
    "✨ لا تنتظر الفرصة، اصنعها بنفسك.",
]

def get_random_quote():
    return random.choice(QUOTES)

# ELKING SEIF| t.me/V_1001_V| ELKING_HA

# ==========================================
# 🎨 محرك Rich Messages
# ==========================================
class ButtonStyle(str, Enum):
    PRIMARY = "primary"
    SUCCESS = "success"
    DANGER = "danger"

class RichMessageButton:
    def __init__(self, text: str, callback_data: Optional[str] = None,
                 url: Optional[str] = None, style: ButtonStyle = ButtonStyle.PRIMARY,
                 icon: Optional[str] = None):
        self.text = text
        self.callback_data = callback_data
        self.url = url
        self.style = style
        self.icon = icon

class RichMessageRow:
    def __init__(self, buttons: List[RichMessageButton], center: bool = True):
        self.buttons = buttons
        self.center = center

def _style_to_str(style) -> str:
    if not style: return "primary"
    if style == ButtonStyle.SUCCESS or style == "success": return "success"
    if style == ButtonStyle.DANGER or style == "danger": return "danger"
    return "primary"

def _btn_to_tag(btn: RichMessageButton) -> str:
    label = html.escape(str(btn.text), quote=False)
    style = _style_to_str(btn.style)
    icon_attr = f' icon-custom-emoji-id="{btn.icon}"' if getattr(btn, "icon", None) else ""
    if btn.callback_data is not None:
        data = html.escape(str(btn.callback_data), quote=True)
        return f'<tg-button type="callback_data" style="{style}" data="{data}"{icon_attr}>{label}</tg-button>'
    if btn.url:
        url = html.escape(str(btn.url), quote=True)
        return f'<tg-button type="url" style="{style}" url="{url}"{icon_attr}>{label}</tg-button>'
    return ""

async def send_rich(bot_token: str, chat_id: int, blocks, reply_to=None,
                    edit_message_id=None, is_rtl=True):
    text_parts = []
    button_rows_html = ""
    for block in blocks:
        if isinstance(block, RichMessageRow):
            tags = "".join(_btn_to_tag(b) for b in block.buttons)
            if tags:
                align = "center" if block.center else "left"
                button_rows_html += f'<tg-button-row align="{align}">{tags}</tg-button-row>'
            continue
        if isinstance(block, str):
            text_parts.append(block)
            continue
        if isinstance(block, dict):
            btype = block.get("type")
            if btype == "text":
                text_parts.append(str(block.get("text", "")))
            elif btype == "buttons":
                tags = "".join(_btn_to_tag(b) for b in block.get("buttons", []))
                if tags:
                    align = "center" if block.get("center", True) else "left"
                    button_rows_html += f'<tg-button-row align="{align}">{tags}</tg-button-row>'
    full_html = "".join(text_parts) + button_rows_html
    if not full_html.strip(): full_html = "ㅤ"
    payload = {"chat_id": chat_id, "rich_message": {"html": full_html, "is_rtl": is_rtl}}
    method = "sendRichMessage"
    if edit_message_id:
        payload["message_id"] = edit_message_id
        method = "editMessageText"
    elif reply_to:
        payload["reply_parameters"] = {"message_id": reply_to}
    try:
        timeout = aiohttp.ClientTimeout(total=15)
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.post(f"https://api.telegram.org/bot{bot_token}/{method}", json=payload) as resp:
                res = await resp.json(content_type=None)
                if res.get("ok"): return res.get("result")
                print(f"[send_rich] فشل {method}: {res.get('description')}")
                return None
    except Exception as e:
        print(f"[send_rich] استثناء: {e}")
        return None

async def send_rich_msg(chat_id, text, buttons_rows=None, edit_message_id=None):
    blocks = [text]
    if buttons_rows:
        blocks.extend(buttons_rows)
    return await send_rich(BOT_TOKEN, chat_id, blocks, edit_message_id=edit_message_id)

# ELKING SEIF| t.me/V_1001_V| ELKING_HA

# ==========================================
# 🔁 Async Helpers
# ==========================================
def _run_async(coro):
    try:
        loop = asyncio.new_event_loop()
        return loop.run_until_complete(coro)
    except: pass

def _sync_edit(bot_app, cid, mid, text):
    try: _run_async(bot_app.bot.edit_message_text(chat_id=cid, message_id=mid, text=text, parse_mode="HTML"))
    except: pass

def _sync_edit_rich(bot_app, cid, mid, text):
    try: _run_async(send_rich_msg(cid, text, edit_message_id=mid))
    except: pass

def _sync_edit_rich_kb(bot_app, cid, mid, text, rows):
    try: _run_async(send_rich_msg(cid, text, rows, edit_message_id=mid))
    except: pass

# ELKING SEIF| t.me/V_1001_V| ELKING_HA

# ==========================================
# 🛡️ الاشتراك الإجباري
# ==========================================
async def check_sub(bot, user_id):
    channels = [DEV_CHANNEL_USERNAME, PROOF_CHANNEL_USERNAME, OTP_CHANNEL_USERNAME]
    for ch in channels:
        try:
            member = await bot.get_chat_member(ch, user_id)
            if member.status not in ['creator', 'administrator', 'member']:
                return False
        except Exception as e:
            logger.error(f"Sub check error for {ch}: {e}")
    return True

async def send_sub_msg(chat_id, context):
    text = (
        f"<p><b><mark>{ce('lock')} الاشتراك الإجباري</mark></b></p>"
        f"<blockquote><p>{ce('smile')} <b>أهلاً بك عزيزي!</b></p>"
        f"<p>قبل ما تقدر تستخدم خدمات البوت، لازم تشترك في قنواتنا الأول 👇</p></blockquote>"
        f"<p>{ce('speech')} <b>قناة المطور:</b> {DEV_CHANNEL_USERNAME}</p>"
        f"<p>{ce('shield')} <b>قناة الثقة:</b> {PROOF_CHANNEL_USERNAME}</p>"
        f"<p>{ce('flash')} <b>قناة {OTP_CHANNEL_DISPLAY}:</b> {OTP_CHANNEL_USERNAME}</p>"
        f"<hr/>"
        f"<p>{ce('warning')} <b>بعد الاشتراك في كل القنوات، اضغط زر «تحقق»</b></p>"
    )
    rows = [
        RichMessageRow([RichMessageButton("قناة المطور", url=DEV_CHANNEL_URL, style=ButtonStyle.PRIMARY, icon=E["speech"])]),
        RichMessageRow([RichMessageButton("قناة الثقة", url=PROOF_CHANNEL_URL, style=ButtonStyle.PRIMARY, icon=E["shield"])]),
        RichMessageRow([RichMessageButton(f"{OTP_CHANNEL_DISPLAY}", url=OTP_CHANNEL_URL, style=ButtonStyle.PRIMARY, icon=E["flash"])]),
        RichMessageRow([RichMessageButton("تحقق من الاشتراك", callback_data="check_sub", style=ButtonStyle.SUCCESS, icon=E["check"])])
    ]
    await send_rich_msg(chat_id, text, rows)

# ELKING SEIF| t.me/V_1001_V| ELKING_HA

# ==========================================
# 🎯 محرك Qureo
# ==========================================
class QureoClient:
    BASE = "https://me-tp.qureo.education/api/study"
    LOGIN = "https://me-portal.qureo.education/oauth2/password-login"
    USERINFO = "https://me-portal.qureo.education/oauth2/userinfo"
    TP_HOME = "https://me-tp.qureo.education/"

    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/156.0.0.0 Safari/537.36",
            "Content-Type": "application/json",
            "origin": "https://me-portal.qureo.education",
            "referer": "https://me-portal.qureo.education/login",
            "accept-language": "en-US,en;q=0.9,ar;q=0.8",
        })
        self.userinfo = {}
        self.courses = []

    def login(self, student_id, password):
        r = self.session.post(self.LOGIN, data=json.dumps({"student_id": student_id, "password": password}),
                              allow_redirects=False, timeout=TIMEOUT)
        if r.status_code not in (200, 302):
            raise RuntimeError(f"Login failed (HTTP {r.status_code})")
        u = self.session.get(self.USERINFO, timeout=TIMEOUT)
        self.userinfo = safe_json(u) or {}
        if not self.userinfo.get("id"):
            raise RuntimeError("Invalid credentials or missing profile")
        raw = self.userinfo.get("available_courses") or []
        real = [c for c in raw if "trial" not in (c.get("course_code") or "").lower()]
        self.courses = real or raw
        return self.userinfo

    def find_course(self, keyword):
        kw = keyword.lower()
        for c in self.courses:
            text = f"{c.get('course_code', '')} {c.get('content_id', '')}".lower()
            if kw in text:
                return c
        return None

    def _select_course(self, content_id):
        self.session.headers.update({"referer": self.TP_HOME})
        self.session.cookies.set("student_selected_content_id", content_id, domain="me-tp.qureo.education")
        self.session.get(f"{self.TP_HOME}?content_id={content_id}", allow_redirects=False, timeout=TIMEOUT)
        self.session.get(f"{self.BASE}/students/me", allow_redirects=True, timeout=TIMEOUT)

    def _get_section_id(self, content_id):
        data = safe_json(self.session.get(f"{self.BASE}/courses/{content_id}", timeout=TIMEOUT)) or {}
        basic = data.get("basic_section")
        if isinstance(basic, dict) and basic.get("id") is not None:
            return basic["id"]
        sections = data.get("sections")
        if isinstance(sections, list) and sections:
            if isinstance(sections[0], dict) and sections[0].get("id") is not None:
                return sections[0]["id"]
        return 5 if "javascript" in content_id.lower() else None

    def _get_test_result(self, cid, is_review):
        path = "review/result" if is_review else "test/result"
        data = safe_json(self.session.get(f"{self.BASE}/students/chapters/{cid}/{path}", timeout=TIMEOUT))
        if isinstance(data, dict) and "result" in data:
            return data["result"]
        return data or {}

    def _extract_answers(self, result):
        answers = {}
        for c in result.get("choice_results", []):
            correct = next((ch["choice"]["id"] for ch in c.get("choices", []) if ch.get("correct")), None)
            if correct:
                answers[c["question_id"]] = ("choice", correct)
        for d in result.get("description_results", []):
            if d.get("model_answer"):
                answers[d["question_id"]] = ("desc", d["model_answer"])
        return answers

    def _solve_try_talk(self, talk, default_lang):
        talk_type = talk.get("type", "try")
        body = talk.get("body") or {}
        codes = body.get("codes", [])
        if not codes: return
        code = next((c for c in codes if c.get("editable")), codes[0])
        editor_type = body.get("editor_type", "code")
        lang = code.get("lang") or default_lang
        url = f"{self.BASE}/students/lecture-talks/{talk['id']}"
        if editor_type == "demo":
            self.session.put(url, json={"value": {f"{talk_type}_demo": {"lang": lang, "answer": code.get("code") or ""}}}, timeout=TIMEOUT)
            return
        if editor_type in ("part", "line"):
            placeholders = code.get("placeholders") or []
            if not placeholders: return
            partial = [{"name": p.get("name", ""), "code": p.get("model_answer", "")} for p in placeholders]
            r = self.session.put(url, json={"value": {f"{talk_type}_partial": {"lang": lang, "answers": partial}}}, timeout=TIMEOUT)
            if r.status_code != 200:
                values = [p.get("model_answer", "") for p in placeholders]
                self.session.put(url, json={"value": {talk_type: {"lang": lang, "answer": json.dumps({"parts": values})}}}, timeout=TIMEOUT)
            return
        answer = code.get("model_answer") or ""
        if answer:
            self.session.put(url, json={"value": {talk_type: {"lang": lang, "answer": answer}}}, timeout=TIMEOUT)

    def _solve_talk(self, talk, default_lang):
        ttype = talk.get("type")
        body = talk.get("body") or {}
        url = f"{self.BASE}/students/lecture-talks/{talk['id']}"
        if ttype in ("choice_question", "choice_survey"):
            choices = body.get("choices", [])
            if choices:
                self.session.put(url, json={"value": {ttype: {"value": choices[0]["value"]}}}, timeout=TIMEOUT)
        elif ttype == "puzzle":
            model = body.get("model_answer") or [c.get("id", "") for c in (body.get("cards") or []) if isinstance(c, dict) and c.get("id")]
            if model:
                self.session.put(url, json={"value": {"puzzle": {"answer": model}}}, timeout=TIMEOUT)
        elif ttype in ("try", "try_large"):
            self._solve_try_talk(talk, default_lang)

    def _solve_lectures(self, lectures, default_lang):
        for lec in lectures:
            lid = lec["id"]
            self.session.put(f"{self.BASE}/students/lectures/{lid}", timeout=TIMEOUT)
            lec_data = safe_json(self.session.get(f"{self.BASE}/lectures/{lid}", timeout=TIMEOUT)) or {}
            for talk in lec_data.get("talks", []):
                self._solve_talk(talk, default_lang)
            self.session.put(f"{self.BASE}/students/lectures/{lid}/complete", timeout=TIMEOUT)
            time.sleep(0.05)

    def _answer_question(self, qid, typ, val, is_review):
        path = "review-questions" if is_review else "test-questions"
        if typ == "choice":
            self.session.put(f"{self.BASE}/students/{path}/{qid}/answer/choice", json={"choice_id": val}, timeout=TIMEOUT)
        else:
            self.session.put(f"{self.BASE}/students/{path}/{qid}/answer/description", json={"answer_code": val}, timeout=TIMEOUT)

    def _fill_dummy(self, questions, is_review, default_lang):
        for q in questions:
            if not isinstance(q, dict) or "question" not in q: continue
            qid = q["question"]["id"]
            choices = q.get("choices")
            if choices:
                self._answer_question(qid, "choice", choices[0]["id"], is_review)
            elif q.get("descriptions") is not None:
                descs = q.get("descriptions") or []
                editable = next((d for d in descs if isinstance(d, dict) and d.get("editable")), descs[0] if descs else {})
                lang = (editable.get("lang") if isinstance(editable, dict) else None) or default_lang
                dummy = "print()" if "python" in lang.lower() else "console.log();"
                self._answer_question(qid, "desc", dummy, is_review)

    def _submit_answers(self, questions, answers, is_review):
        for q in questions:
            if not isinstance(q, dict) or "question" not in q: continue
            qid = q["question"]["id"]
            if qid in answers:
                typ, val = answers[qid]
                self._answer_question(qid, typ, val, is_review)

    def _solve_chapter(self, cid, is_review, default_lang, update_status):
        ch = safe_json(self.session.get(f"{self.BASE}/chapters/{cid}", timeout=TIMEOUT)) or {}
        if not ch: return 0, 0
        lectures = sorted(ch.get("lectures", []), key=lambda x: x["seq"])
        total = (ch.get("chapter") or {}).get("question_count", 0)
        state = safe_json(self.session.get(f"{self.BASE}/students/chapters/{cid}/test", timeout=TIMEOUT)) or {}
        result = self._get_test_result(cid, is_review)
        correct = result.get("correct_count", 0) or 0
        if not state.get("work_in_process") and state.get("visible_result") and correct >= total:
            return correct, total
        update_status(f"Ch {cid} | Lectures")
        self._solve_lectures(lectures, default_lang)
        if total == 0 or correct >= total:
            return correct, total
        update_status(f"Ch {cid} | Test")
        self.session.put(f"{self.BASE}/students/chapters/{cid}/test", timeout=TIMEOUT)
        time.sleep(0.3)
        questions = safe_json(self.session.get(f"{self.BASE}/chapters/{cid}/test", timeout=TIMEOUT))
        if not isinstance(questions, list) or not questions:
            return correct, total
        answers = self._extract_answers(result)
        if len(answers) < len(questions):
            update_status(f"Ch {cid} | Probing")
            self._fill_dummy(questions, is_review, default_lang)
            time.sleep(1.2)
            result = self._get_test_result(cid, is_review)
            correct = result.get("correct_count", 0) or 0
            answers = self._extract_answers(result)
            if correct >= total: return correct, total
            self.session.put(f"{self.BASE}/students/chapters/{cid}/test", timeout=TIMEOUT)
            time.sleep(0.5)
            questions = safe_json(self.session.get(f"{self.BASE}/chapters/{cid}/test", timeout=TIMEOUT))
            if not isinstance(questions, list) or not questions:
                return correct, total
        update_status(f"Ch {cid} | Solving")
        self._submit_answers(questions, answers, is_review)
        time.sleep(1.2)
        result = self._get_test_result(cid, is_review)
        correct = result.get("correct_count", 0) or 0
        if 0 < correct < total:
            answers = self._extract_answers(result)
            if len(answers) >= total:
                update_status(f"Ch {cid} | Retry")
                self.session.put(f"{self.BASE}/students/chapters/{cid}/test", timeout=TIMEOUT)
                time.sleep(0.5)
                questions = safe_json(self.session.get(f"{self.BASE}/chapters/{cid}/test", timeout=TIMEOUT))
                if isinstance(questions, list) and questions:
                    self._submit_answers(questions, answers, is_review)
                    time.sleep(1.2)
                    result = self._get_test_result(cid, is_review)
                    correct = result.get("correct_count", 0) or 0
        return correct, total

    def run_course(self, course, label, cid_tg, msg_id, bot_app):
        start_t = time.time()
        content_id = course["content_id"]
        default_lang = "python" if "python" in content_id.lower() else "javascript"
        self._select_course(content_id)
        section_id = self._get_section_id(content_id)
        if section_id is None:
            _sync_edit(bot_app, cid_tg, msg_id, f"<p>{ce('cross')} Section not found!</p>")
            return None
        chapters = (safe_json(self.session.get(f"{self.BASE}/sections/{section_id}", timeout=TIMEOUT)) or {}).get("chapters", [])
        if not chapters:
            _sync_edit(bot_app, cid_tg, msg_id, f"<p>{ce('cross')} No chapters found!</p>")
            return None
        chapters.sort(key=lambda c: c.get("seq", 0))
        total = len(chapters)
        done = 0
        fail = 0
        total_q = 0
        total_correct = 0
        last_update = 0
        for idx, ch in enumerate(chapters):
            if not USERS.get(cid_tg, {}).get("running"): break
            is_review = ch.get("test_type", "review") == "review"
            try:
                correct, t_q = self._solve_chapter(ch["id"], is_review, default_lang, lambda st: None)
                total_q += t_q
                total_correct += correct
                done += 1
            except Exception:
                fail += 1
            if time.time() - last_update > 3:
                pct = int(((idx+1)/total)*100)
                bar = "█"*(pct//10) + "░"*(10-(pct//10))
                txt = (
                    f"<p><b><mark>{ce('flash')} جاري حل {html.escape(label)}...</mark></b></p>"
                    f"<blockquote><p>{ce('chart')} <b>التقدم:</b> [{bar}] {pct}%</p>"
                    f"<p>{ce('book')} <b>الفصول:</b> {idx+1} / {total}</p>"
                    f"<p>{ce('clock')} <b>الوقت:</b> {fmt_duration(time.time()-start_t)}</p></blockquote>"
                    f"<p>{ce('bulb')} <b>{get_random_quote()}</b></p>"
                )
                _sync_edit_rich(bot_app, cid_tg, msg_id, txt)
                last_update = time.time()
        duration = time.time() - start_t
        DB["success" if done > 0 else "failed"] += 1
        DB["total_seconds"] += int(duration)
        save_db(DB)
        _send_proof(bot_app, label, done, total, total_correct, total_q, duration, cid_tg)
        final = (
            f"<p><b><mark>{ce('party')} تم الحل بنجاح!</mark></b></p>"
            f"<blockquote>"
            f"<p>{ce('eyes')} <b>المستخدم:</b> <code>{mask_id(cid_tg)}</code></p>"
            f"<p>{ce('book')} <b>المادة:</b> <b>{html.escape(label)}</b></p>"
            f"<p>{ce('chart')} <b>الفصول:</b> {done} / {total}</p>"
            f"<p>{ce('diamond')} <b>الألماس:</b> {total_correct} / {total_q}</p>"
            f"<p>{ce('clock')} <b>الوقت المستغرق:</b> {fmt_duration(duration)}</p>"
            f"<p>{ce('money')} <b>رصيدك المتبقي:</b> {get_credits(cid_tg)} عملية</p>"
            f"</blockquote>"
            f"<hr/>"
            f"<p>{ce('check')} <b>تم التحقق من الإنجاز بواسطة Kirio Bot</b></p>"
        )
        rows = [
            RichMessageRow([
                RichMessageButton("افتح البوت", url=BOT_LINK, style=ButtonStyle.SUCCESS, icon=E["link"]),
                RichMessageButton("المطور", url=DEV_ACCOUNT_URL, style=ButtonStyle.PRIMARY, icon=E["smile"])
            ]),
            RichMessageRow([RichMessageButton("القائمة الرئيسية", callback_data="main_menu", style=ButtonStyle.PRIMARY, icon=E["home"])])
        ]
        _sync_edit_rich_kb(bot_app, cid_tg, msg_id, final, rows)
        if cid_tg in USERS:
            USERS[cid_tg]["running"] = False
            USERS[cid_tg].pop("login_id", None)
            USERS[cid_tg].pop("password", None)

# ELKING SEIF| t.me/V_1001_V| ELKING_HA

# ==========================================
# 💰 محرك SPX
# ==========================================
class SPXClient:
    BASE = "https://egy.app.spx-learning-square.com/api/v1"
    ORIGIN = "https://egy.app.spx-learning-square.com"

    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": "Mozilla/5.0 (X11; Linux x86_64; rv:159.0) Gecko/20100101 Firefox/159.0",
            "Accept": "application/json, text/plain, */*",
            "Content-Type": "application/json",
            "Origin": self.ORIGIN,
            "Referer": f"{self.ORIGIN}/login",
            "Accept-Language": "en-US,en;q=0.9,ar;q=0.8",
        })
        self.subjects = []

    def login(self, login_id, password):
        r = self.session.post(f"{self.BASE}/auth/login", json={"login_id": login_id, "password": password}, timeout=TIMEOUT)
        body = safe_json(r) or {}
        if r.status_code != 200 or not body.get("success"):
            raise RuntimeError(f"SPX login failed (HTTP {r.status_code})")
        me = safe_json(self.session.get(f"{self.BASE}/auth/me", timeout=TIMEOUT)) or {}
        userinfo = me.get("data") or body.get("data") or {}
        if not userinfo.get("id"):
            raise RuntimeError("SPX profile unavailable")
        raw = (safe_json(self.session.get(f"{self.BASE}/subjects", timeout=TIMEOUT)) or {}).get("data") or []
        valid = [s for s in raw if s.get("kind") != "game" and (s.get("total_items") or 0) > 0]
        self.subjects = valid or [s for s in raw if s.get("kind") != "game"]
        return userinfo

    def _get_curriculum(self, subject_id):
        data = (safe_json(self.session.get(f"{self.BASE}/subjects/{subject_id}/curriculum", timeout=TIMEOUT)) or {}).get("data")
        return data if isinstance(data, list) else []

    def _solve_chapter(self, subject_id, chapter_id):
        r = self.session.get(f"{self.BASE}/chapters/{chapter_id}/blocks", timeout=TIMEOUT)
        if r.status_code != 200: return False
        data = (safe_json(r) or {}).get("data") or {}
        chapter_info = data.get("chapter") or {}
        if chapter_info.get("is_completed"): return True
        cleared = set(chapter_info.get("cleared_block_ids") or [])
        q_blocks = [b for b in (data.get("blocks") or []) if b.get("type") == "question" and b.get("id") not in cleared]
        for block in q_blocks:
            for opt in (block.get("options") or []):
                ans_r = self.session.post(f"{self.BASE}/chapters/{chapter_id}/answer",
                    json={"block_id": block["id"], "selected_option_id": opt["id"], "hint_used": 0}, timeout=TIMEOUT)
                ans_data = (safe_json(ans_r) or {}).get("data") or {}
                if ans_r.status_code == 200 and ans_data.get("is_correct"): break
                time.sleep(0.03)
        comp_r = self.session.post(f"{self.BASE}/chapters/{chapter_id}/complete", json={}, timeout=TIMEOUT)
        comp_body = safe_json(comp_r) or {}
        if comp_r.status_code == 200 and comp_body.get("success"):
            self.session.post(f"{self.BASE}/subjects/{subject_id}/achievements/unlock", json={}, timeout=TIMEOUT)
            return True
        return False

    def _complete_review(self, review_id):
        self.session.get(f"{self.BASE}/reviews/{review_id}/items", timeout=TIMEOUT)
        r = self.session.post(f"{self.BASE}/reviews/{review_id}/complete", json={}, timeout=TIMEOUT)
        return r.status_code == 200 and bool((safe_json(r) or {}).get("success"))

    def _solve_test(self, test_id):
        known_correct = {}
        tried_wrong = {}
        best_passed = False
        for rnd in range(1, 11):
            start_r = self.session.post(f"{self.BASE}/tests/{test_id}/start", json={}, timeout=TIMEOUT)
            if start_r.status_code != 200: return best_passed
            data = (safe_json(start_r) or {}).get("data") or {}
            test_questions = data.get("test_questions") or []
            options_dict = data.get("options") or {}
            if not test_questions: return False
            chosen_map = {}
            for tq in test_questions:
                tq_id = tq["id"]
                q_id = str(tq["question_id"])
                opts = options_dict.get(q_id) or []
                if not opts: continue
                if q_id in known_correct:
                    selected_id = known_correct[q_id]
                else:
                    bad = tried_wrong.get(q_id, set())
                    selected_id = next((o["id"] for o in opts if o["id"] not in bad), opts[0]["id"])
                chosen_map[tq_id] = (q_id, selected_id)
                self.session.put(f"{self.BASE}/tests/{test_id}/questions/{tq_id}/answer", json={"selected_option_id": selected_id}, timeout=TIMEOUT)
            sub_r = self.session.post(f"{self.BASE}/tests/{test_id}/submit", json={}, timeout=TIMEOUT)
            sub_body = safe_json(sub_r) or {}
            if sub_r.status_code != 200 or not sub_body.get("success"): return best_passed
            sub_data = sub_body.get("data") or {}
            resp_info = sub_data.get("response") or {}
            score = resp_info.get("total_score", 0) or 0
            if resp_info.get("passed"): best_passed = True
            for qr in sub_data.get("question_responses") or []:
                tq_id = qr.get("test_question_id")
                if tq_id not in chosen_map: continue
                q_id, opt_id = chosen_map[tq_id]
                if qr.get("correct_option_id") is not None:
                    known_correct[q_id] = qr["correct_option_id"]
                elif qr.get("is_correct"):
                    known_correct[q_id] = opt_id
                else:
                    tried_wrong.setdefault(q_id, set()).add(opt_id)
            if score >= 100: return True
            time.sleep(0.3)
        return best_passed

    def run_all(self, cid_tg, msg_id, bot_app):
        start_t = time.time()
        if not self.subjects:
            _sync_edit_rich(bot_app, cid_tg, msg_id, f"<p>{ce('cross')} لا توجد مواد مالية.</p>")
            return
        done_total = 0
        fail_total = 0
        for sub in self.subjects:
            if not USERS.get(cid_tg, {}).get("running"): break
            sid = sub["id"]
            label = sub.get("name") or f"Financial Literacy ({sid})"
            self.session.headers.update({"Referer": f"{self.ORIGIN}/subjects/{sid}/curriculum"})
            self.session.post(f"{self.BASE}/subjects/{sid}/media-cookie", json={}, timeout=TIMEOUT)
            curriculum = self._get_curriculum(sid)
            last_update = 0
            while USERS.get(cid_tg, {}).get("running"):
                curriculum = self._get_curriculum(sid)
                if not curriculum: break
                all_items = [item for unit in curriculum for item in (unit.get("items") or [])]
                done_count = sum(1 for item in all_items if item.get("is_completed"))
                if time.time() - last_update > 3:
                    pct = int((done_count/max(len(all_items), 1))*100)
                    bar = "█"*(pct//10) + "░"*(10-(pct//10))
                    txt = (
                        f"<p><b><mark>{ce('flash')} جاري حل الثقافة المالية...</mark></b></p>"
                        f"<blockquote><p>{ce('chart')} <b>التقدم:</b> [{bar}] {pct}%</p>"
                        f"<p>{ce('book')} <b>العناصر:</b> {done_count} / {len(all_items)}</p>"
                        f"<p>{ce('clock')} <b>الوقت:</b> {fmt_duration(time.time()-start_t)}</p></blockquote>"
                        f"<p>{ce('bulb')} <b>{get_random_quote()}</b></p>"
                    )
                    _sync_edit_rich(bot_app, cid_tg, msg_id, txt)
                    last_update = time.time()
                next_item = None
                for unit in curriculum:
                    for item in unit.get("items") or []:
                        if item.get("is_unlocked") and not item.get("is_completed"):
                            next_item = item
                            break
                    if next_item: break
                if not next_item: break
                item_id = next_item["id"]
                item_type = next_item.get("item_type", "")
                try:
                    if item_type == "chapter": ok = self._solve_chapter(sid, item_id)
                    elif item_type == "review": ok = self._complete_review(item_id)
                    elif item_type == "test": ok = self._solve_test(item_id)
                    else: break
                except requests.exceptions.Timeout:
                    time.sleep(1); continue
                except Exception: break
                if ok: done_total += 1
                else:
                    fail_total += 1
                    break
                time.sleep(0.1)
        duration = time.time() - start_t
        DB["success" if done_total > 0 else "failed"] += 1
        DB["total_seconds"] += int(duration)
        save_db(DB)
        _send_proof(bot_app, "الثقافة المالية", done_total, done_total + fail_total, done_total, done_total + fail_total, duration, cid_tg)
        final = (
            f"<p><b><mark>{ce('party')} تم الحل بنجاح!</mark></b></p>"
            f"<blockquote>"
            f"<p>{ce('eyes')} <b>المستخدم:</b> <code>{mask_id(cid_tg)}</code></p>"
            f"<p>{ce('book')} <b>المادة:</b> <b>الثقافة المالية</b></p>"
            f"<p>{ce('chart')} <b>العناصر:</b> {done_total} / {done_total + fail_total}</p>"
            f"<p>{ce('clock')} <b>الوقت المستغرق:</b> {fmt_duration(duration)}</p>"
            f"<p>{ce('money')} <b>رصيدك المتبقي:</b> {get_credits(cid_tg)} عملية</p>"
            f"</blockquote>"
            f"<hr/>"
            f"<p>{ce('check')} <b>تم التحقق من الإنجاز بواسطة Kirio Bot</b></p>"
        )
        rows = [
            RichMessageRow([
                RichMessageButton("افتح البوت", url=BOT_LINK, style=ButtonStyle.SUCCESS, icon=E["link"]),
                RichMessageButton("المطور", url=DEV_ACCOUNT_URL, style=ButtonStyle.PRIMARY, icon=E["smile"])
            ]),
            RichMessageRow([RichMessageButton("القائمة الرئيسية", callback_data="main_menu", style=ButtonStyle.PRIMARY, icon=E["home"])])
        ]
        _sync_edit_rich_kb(bot_app, cid_tg, msg_id, final, rows)
        if cid_tg in USERS:
            USERS[cid_tg]["running"] = False
            USERS[cid_tg].pop("login_id", None)
            USERS[cid_tg].pop("password", None)

# ELKING SEIF| t.me/V_1001_V| ELKING_HA

# ==========================================
# 📢 إرسال الإثبات
# ==========================================
def _send_proof(bot_app, label, done, total, correct, total_q, duration, cid_tg):
    masked = mask_id(cid_tg)
    proof = (
        f"<p><b><mark>{ce('party')} مادة اتحلت!</mark></b></p>"
        f"<blockquote>"
        f"<p>{ce('eyes')} <b>المستخدم:</b> <code>{masked}</code></p>"
        f"<p>{ce('book')} <b>المادة:</b> <b>{html.escape(label)}</b></p>"
        f"<p>{ce('chart')} <b>الفصول:</b> {done} / {total}</p>"
        f"<p>{ce('diamond')} <b>الألماس:</b> {correct} / {total_q}</p>"
        f"<p>{ce('clock')} <b>الوقت:</b> {fmt_duration(duration)}</p>"
        f"<p>{ce('money')} <b>رصيده المتبقي:</b> {get_credits(cid_tg)} عملية</p>"
        f"</blockquote>"
        f"<hr/>"
        f"<p>{ce('check')} <b>تم التحقق من الإنجاز بواسطة Kirio Bot</b></p>"
        f"<p>{ce('bulb')} {get_random_quote()}</p>"
    )
    rows = [
        RichMessageRow([
            RichMessageButton("افتح البوت", url=BOT_LINK, style=ButtonStyle.SUCCESS, icon=E["link"]),
            RichMessageButton("المطور", url=DEV_ACCOUNT_URL, style=ButtonStyle.PRIMARY, icon=E["smile"])
        ])
    ]
    try: _run_async(send_rich_msg(OWNER_ID, proof, rows))
    except: pass
    try: _run_async(send_rich_msg(PROOF_CHANNEL_USERNAME, proof, rows))
    except Exception as e: logger.error(f"Proof channel: {e}")

# ELKING SEIF| t.me/V_1001_V| ELKING_HA

# ==========================================
# 🎨 لوحات المفاتيح
# ==========================================
def get_main_keyboard_rows(user_id):
    c = get_credits(user_id)
    rows = [
        RichMessageRow([
            RichMessageButton("منصة Qureo (المدارس)", callback_data="qureo_schools", style=ButtonStyle.SUCCESS, icon=E["book"]),
            RichMessageButton("الثقافة المالية", callback_data="sel_spx", style=ButtonStyle.SUCCESS, icon=E["money"])
        ]),
        RichMessageRow([
            RichMessageButton("طريقة الدفع والاشتراك ⚡", callback_data="payment_guide", style=ButtonStyle.SUCCESS, icon=E["guide"]),
        ]),
        RichMessageRow([
            RichMessageButton("⚠️ تنبيه", callback_data="warning_alert", style=ButtonStyle.DANGER, icon=E["warning_alert"]),
            RichMessageButton("📞 الدعم", callback_data="support", style=ButtonStyle.PRIMARY, icon=E["phone"])
        ]),
        RichMessageRow([
            RichMessageButton("قناة المطور", url=DEV_CHANNEL_URL, style=ButtonStyle.PRIMARY, icon=E["speech"]),
            RichMessageButton("قناة الثقة", url=PROOF_CHANNEL_URL, style=ButtonStyle.PRIMARY, icon=E["shield"])
        ]),
        RichMessageRow([
            RichMessageButton(f"رصيدي: {c} عملية", callback_data="my_balance", style=ButtonStyle.SUCCESS, icon=E["diamond"]),
            RichMessageButton("شحن VIP", callback_data="subscribe_now", style=ButtonStyle.DANGER, icon=E["money"]),
        ]),
        RichMessageRow([RichMessageButton("القائمة الرئيسية", callback_data="main_menu", style=ButtonStyle.PRIMARY, icon=E["home"])])
    ]
    if user_id == OWNER_ID:
        rows.insert(0, RichMessageRow([RichMessageButton("لوحة التحكم", callback_data="admin_panel", style=ButtonStyle.DANGER, icon=E["crown"])]))
    return rows


def get_qureo_schools_rows():
    """أزرار أنواع المدارس — مرتبة زي نظام اللغات"""
    rows = []
    for key in ["technical", "general", "baccalaureate", "languages",
                "industrial", "commercial", "agriculture", "hotel", "azhar"]:
        data = SCHOOL_TYPES[key]
        rows.append(RichMessageRow([
            RichMessageButton(
                f"{data['badge']} {data['label']}",
                callback_data=f"qs_{key}",
                style=ButtonStyle.PRIMARY,
                icon=E[data["icon"]]
            )
        ]))
    rows.append(RichMessageRow([RichMessageButton("رجوع", callback_data="main_menu", style=ButtonStyle.DANGER, icon=E["down"])]))
    return rows


def get_qureo_grades_rows(school_key):
    """أزرار الصفوف — نفس تنسيق get_langs_keyboard_rows"""
    return [
        RichMessageRow([
            RichMessageButton("حل أولى ثانوي", callback_data=f"qg_{school_key}_g1", style=ButtonStyle.SUCCESS, icon=E["medal3"]),
            RichMessageButton("حل تانية ثانوي", callback_data=f"qg_{school_key}_g2", style=ButtonStyle.SUCCESS, icon=E["medal2"])
        ]),
        RichMessageRow([RichMessageButton("رجوع", callback_data="qureo_schools", style=ButtonStyle.DANGER, icon=E["down"])])
    ]


def get_qureo_subjects_rows(school_key, grade_key):
    """أزرار المواد — نفس تنسيق get_grade2_subjects_keyboard_rows"""
    rows = []
    subs = QUREO_SUBJECTS.get(school_key, {}).get(grade_key, [])
    for kw, label, plat in subs:
        if plat == "js":
            icon = E["flash"]
            cb = f"qsub_{school_key}_{grade_key}_javascript_js"
        elif plat == "python":
            icon = E["flash"]
            cb = f"qsub_{school_key}_{grade_key}_python_python"
        else:  # spx
            icon = E["money"]
            cb = f"qsub_{school_key}_{grade_key}_spx_spx"
        rows.append(RichMessageRow([
            RichMessageButton(f"حل {label}", callback_data=cb, style=ButtonStyle.PRIMARY, icon=icon)
        ]))
    rows.append(RichMessageRow([RichMessageButton("رجوع", callback_data=f"qs_{school_key}", style=ButtonStyle.DANGER, icon=E["down"])]))
    return rows


def get_langs_keyboard_rows():
    return [
        RichMessageRow([
            RichMessageButton("حل أولى ثانوي", callback_data="grade_1", style=ButtonStyle.SUCCESS, icon=E["medal3"]),
            RichMessageButton("حل ثانية ثانوي", callback_data="grade_2", style=ButtonStyle.SUCCESS, icon=E["medal2"])
        ]),
        RichMessageRow([RichMessageButton("رجوع", callback_data="main_menu", style=ButtonStyle.DANGER, icon=E["down"])])
    ]

def get_grade2_subjects_keyboard_rows():
    return [
        RichMessageRow([RichMessageButton("حل جافا سكريبت", callback_data="sel_js_2", style=ButtonStyle.PRIMARY, icon=E["flash"])]),
        RichMessageRow([RichMessageButton("حل بايثون", callback_data="sel_python_2", style=ButtonStyle.PRIMARY, icon=E["flash"])]),
        RichMessageRow([RichMessageButton("رجوع", callback_data="cat_lang", style=ButtonStyle.DANGER, icon=E["down"])])
    ]

def get_admin_keyboard_rows():
    return [
        RichMessageRow([
            RichMessageButton("الإحصائيات", callback_data="admin_stats", style=ButtonStyle.SUCCESS, icon=E["chart"]),
            RichMessageButton("التقارير المالية", callback_data="admin_finance", style=ButtonStyle.SUCCESS, icon=E["money"])
        ]),
        RichMessageRow([RichMessageButton("إدارة المستخدمين", callback_data="admin_users", style=ButtonStyle.PRIMARY, icon=E["eyes"])]),
        RichMessageRow([
            RichMessageButton("طلبات الشحن", callback_data="admin_pending_pays", style=ButtonStyle.PRIMARY, icon=E["clock"]),
            RichMessageButton("سجل المدفوعات", callback_data="admin_payment_logs", style=ButtonStyle.PRIMARY, icon=E["chart"])
        ]),
        RichMessageRow([
            RichMessageButton("منح رصيد", callback_data="admin_grant_credits", style=ButtonStyle.SUCCESS, icon=E["plus"]),
            RichMessageButton("خصم رصيد", callback_data="admin_remove_credits", style=ButtonStyle.DANGER, icon=E["trash"])
        ]),
        RichMessageRow([
            RichMessageButton("حظر", callback_data="admin_ban", style=ButtonStyle.DANGER, icon=E["lock"]),
            RichMessageButton("فك حظر", callback_data="admin_unban", style=ButtonStyle.SUCCESS, icon=E["check"])
        ]),
        RichMessageRow([RichMessageButton("إذاعة", callback_data="admin_broadcast", style=ButtonStyle.PRIMARY, icon=E["speech"])]),
        RichMessageRow([RichMessageButton("رجوع", callback_data="main_menu", style=ButtonStyle.PRIMARY, icon=E["down"])])
    ]

# ELKING SEIF| t.me/V_1001_V| ELKING_HA

async def _send_welcome(chat_id, context, name):
    credits = get_credits(chat_id)
    text = (
        f"<p><b><mark>{ce('sparkles')} أهلاً بك في بوت Kirio {ce('crown')}</mark></b></p>"
        f"<blockquote>"
        f"<p>{ce('rocket')} <b>البوت الأول لحل منصة Qureo باحترافية</b></p>"
        f"<p>{ce('flash')} سرعة فائقة | {ce('star')} دقة عالية | {ce('shield')} دعم فني</p>"
        f"<p>{ce('diamond')} <b>رصيدك:</b> <code>{credits} عملية</code></p>"
        f"</blockquote>"
        f"<p>{ce('pin')} <b>اختر الخدمة المطلوبة من القائمة أدناه:</b></p>"
        f"<p>{ce('bulb')} <b>{get_random_quote()}</b></p>"
    )
    rows = get_main_keyboard_rows(chat_id)
    res = await send_rich_msg(chat_id, text, rows)
    if not res:
        try:
            kb = InlineKeyboardMarkup([[InlineKeyboardButton("القائمة الرئيسية", callback_data="main_menu", style="primary")]])
            await context.bot.send_message(chat_id, text, reply_markup=kb, parse_mode="HTML")
        except: pass

# ==========================================
# 💳 شاشات الدفع
# ==========================================
async def send_packages_screen(chat_id, edit_message_id=None):
    text = (
        f"<p><b><mark>{ce('crown')} اختر الباقة المناسبة</mark></b></p>"
        f"<blockquote><p>{ce('money')} <b>الباقات المتاحة:</b></p></blockquote>"
    )
    rows = []
    for pid, p in PACKAGES.items():
        rows.append(RichMessageRow([
            RichMessageButton(
                f"{p['badge']} {p['label']} - {p['price']}ج",
                callback_data=f"pkg_{pid}",
                style=ButtonStyle.SUCCESS if p["price"] >= 60 else ButtonStyle.PRIMARY,
                icon=E["diamond"] if p["price"] >= 60 else E["money"]
            )
        ]))
    rows.append(RichMessageRow([RichMessageButton("رجوع", callback_data="main_menu", style=ButtonStyle.DANGER, icon=E["down"])]))
    await send_rich_msg(chat_id, text, rows, edit_message_id=edit_message_id)

async def send_payment_screen(chat_id, package_id="p1", edit_message_id=None):
    uid = str(chat_id)
    credits = get_credits(uid)
    pending = DB["pending_payments"].get(uid)

    if pending:
        pkg = get_package(pending.get("package_id", "p1"))
        text = (
            f"<p><b><mark>{ce('clock')} طلب شحن قيد المراجعة</mark></b></p>"
            f"<blockquote>"
            f"<p>{ce('check')} <b>تم استلام طلبك بنجاح!</b></p>"
            f"<p>{ce('eyes')} <b>اسمك:</b> <code>{html.escape(pending.get('sender_name','—'))}</code></p>"
            f"<p>{ce('flash')} <b>رقمك:</b> <code>{pending.get('sender_number','—')}</code></p>"
            f"<p>{ce('money')} <b>المبلغ:</b> <code>{pending['amount']} ج</code></p>"
            f"<p>{ce('diamond')} <b>الرصيد:</b> <code>{pending['credits']} عملية</code></p>"
            f"<p>{ce('clock')} <b>في انتظار تأكيد المطور...</b></p>"
            f"</blockquote>"
        )
        rows = [
            RichMessageRow([RichMessageButton("إلغاء الطلب", callback_data="cancel_payment", style=ButtonStyle.DANGER, icon=E["cross"])]),
        ]
    else:
        pkg = get_package(package_id)
        text = (
            f"<p><b><mark>{ce('crown')} اشتراك VIP</mark></b></p>"
            f"<blockquote><p>{ce('sparkles')} <b>افتح قوة البوت كاملة!</b></p></blockquote>"
            f"<p><b>{ce('diamond')} الباقة المختارة:</b></p>"
            f"<table>"
            f"<tr><td>{ce('diamond')} العمليات:</td><td>{pkg['credits']}</td></tr>"
            f"<tr><td>{ce('money')} السعر:</td><td>{pkg['price']} ج</td></tr>"
            f"</table>"
            f"<p><b>{ce('eyes')} رصيدك الحالي:</b> {credits}</p>"
            f"<p><b>{ce('flash')} فودافون كاش:</b> <code>{PAYMENT_NUMBER}</code></p>"
            f"<p><b>{ce('smile')} الاسم:</b> <code>{PAYMENT_NAME}</code></p>"
            f"<hr/>"
            f"<p><b>{ce('info')} خطوات الشحن:</b></p>"
            f"<ol>"
            f"<li>حوّل {pkg['price']} ج على الرقم فوق</li>"
            f"<li>اضغط «دفعت - اشحن رصيدي»</li>"
            f"<li>ابعت اسمك + رقمك + سكرين شوت التحويل</li>"
            f"<li>المطور هيأكد ويضيف الرصيد ✅</li>"
            f"</ol>"
        )
        rows = [
            RichMessageRow([RichMessageButton("دفعت - اشحن رصيدي", callback_data=f"pay_{package_id}", style=ButtonStyle.SUCCESS, icon=E["check"])]),
            RichMessageRow([RichMessageButton("اختر باقة أخرى", callback_data="subscribe_now", style=ButtonStyle.PRIMARY, icon=E["refresh"])]),
            RichMessageRow([RichMessageButton("القائمة الرئيسية", callback_data="main_menu", style=ButtonStyle.PRIMARY, icon=E["home"])]),
        ]

    await send_rich_msg(chat_id, text, rows, edit_message_id=edit_message_id)

async def send_sub_activated(chat_id, added=CREDITS_PER_PACK):
    remaining = get_credits(chat_id)
    text = (
        f"<p><b><mark>{ce('party')} تم تفعيل VIP!</mark></b></p>"
        f"<blockquote>"
        f"<p>{ce('check')} <b>تم شحن رصيدك بنجاح!</b></p>"
        f"<p>{ce('gift')} <b>أُضيف لك:</b> <code>{added} عمليات حل</code></p>"
        f"<p>{ce('diamond')} <b>رصيدك الحالي:</b> <code>{remaining} عملية</code></p>"
        f"</blockquote>"
        f"<hr/>"
        f"<p>{ce('rocket')} <b>ابدأ الحل الآن من القائمة الرئيسية</b></p>"
    )
    rows = [
        RichMessageRow([RichMessageButton("ابدأ الحل الآن", callback_data="main_menu", style=ButtonStyle.SUCCESS, icon=E["rocket"])]),
        RichMessageRow([RichMessageButton("رصيدي", callback_data="my_balance", style=ButtonStyle.PRIMARY, icon=E["diamond"])]),
    ]
    await send_rich_msg(chat_id, text, rows)

async def send_no_credits(chat_id, edit_message_id=None):
    text = (
        f"<p><b><mark>{ce('warning')} الرصيد خلص!</mark></b></p>"
        f"<blockquote>"
        f"<p>{ce('siren')} <b>مفيش عمليات متبقية في حسابك</b></p>"
        f"<p>لازم تشحن رصيد عشان تكمل الحل.</p>"
        f"</blockquote>"
        f"<p>{ce('money')} <b>الباقات متاحة:</b> من 3 عمليات بـ 15ج</p>"
        f"<hr/>"
        f"<p>{ce('down')} <b>اضغط اشحن وابدأ من جديد</b></p>"
    )
    rows = [
        RichMessageRow([RichMessageButton("اشحن الآن", callback_data="subscribe_now", style=ButtonStyle.SUCCESS, icon=E["money"])]),
        RichMessageRow([RichMessageButton("القائمة الرئيسية", callback_data="main_menu", style=ButtonStyle.PRIMARY, icon=E["home"])]),
    ]
    await send_rich_msg(chat_id, text, rows, edit_message_id=edit_message_id)

# ==========================================
# 📘 دليل الدفع والاشتراك
# ==========================================
async def send_payment_guide(chat_id, edit_message_id=None):
    text = (
        f"<p><b><mark>{ce('guide')} دليل الشراء والدفع — Kirio Bot</mark></b></p>"
        f"<hr/>"
        f"<p><b>{ce('card')} إيه اللي هتشتريه؟</b></p>"
        f"<blockquote>"
        f"<p>{ce('money')} <b>السعر:</b> <code>15 جنيه فقط</code></p>"
        f"<p>{ce('diamond')} <b>الباقة:</b> <code>3 عمليات حل كاملة</code></p>"
        f"<p>{ce('clock')} <b>الصلاحية:</b> مفتوحة — لحد ما تستهلك الـ 3 عمليات</p>"
        f"<p>{ce('check')} كل عملية = حل مادة كاملة (كل الفصول + الاختبارات)</p>"
        f"</blockquote>"
        f"<hr/>"
        f"<p><b>{ce('money')} طريقة الدفع — فودافون كاش</b></p>"
        f"<blockquote>"
        f"<p>{ce('flash')} <b>رقم المحفظة:</b> <code>{PAYMENT_NUMBER}</code></p>"
        f"<p>{ce('smile')} <b>الاسم:</b> <code>{PAYMENT_NAME}</code></p>"
        f"</blockquote>"
        f"<hr/>"
        f"<p><b>{ce('list')} خطوات الشراء (بالترتيب)</b></p>"
        f"<ol>"
        f"<li>اضغط /start في البوت</li>"
        f"<li>اشترك في القنوات الثلاثة: {DEV_CHANNEL_USERNAME} | {PROOF_CHANNEL_USERNAME} | {OTP_CHANNEL_USERNAME}</li>"
        f"<li>اضغط «تحقق من الاشتراك»</li>"
        f"<li>هتظهرلك شاشة VIP — فيها رقم المحفظة</li>"
        f"<li>حوّل 15 جنيه على رقم فودافون كاش</li>"
        f"<li>اضغط «دفعت - اشحن رصيدي»</li>"
        f"</ol>"
        f"<hr/>"
        f"<p><b>{ce('eyes')} البيانات المطلوبة منك</b></p>"
        f"<blockquote>"
        f"<p><b>الخطوة 1:</b> اسم المُحوِّل (اللي على المحفظة)</p>"
        f"<p><b>الخطوة 2:</b> رقم المُحوِّل (11 رقم)</p>"
        f"<p><b>الخطوة 3:</b> سكرين شوت التحويل يوضح المبلغ + الرقم + التاريخ + رقم العملية</p>"
        f"</blockquote>"
        f"<hr/>"
        f"<p><b>{ce('warning_alert')} شروط السكرين شوت</b></p>"
        f"<blockquote>"
        f"<p>{ce('check')} الصورة واضحة ويظهر فيها المبلغ 15ج</p>"
        f"<p>{ce('check')} يظهر رقم المحفظة المُحوَّل لها + التاريخ + رقم العملية</p>"
        f"<p>{ce('cross')} ممنوع سكرين مقطوع أو مش واضح</p>"
        f"<p>{ce('cross')} ممنوع سكرين مكرر (مستخدم قبل كده)</p>"
        f"<p>{ce('cross')} ممنوع سكرين معدّل (فوتوشوب)</p>"
        f"</blockquote>"
        f"<hr/>"
        f"<p><b>{ce('clock')} بعد إرسال الطلب</b></p>"
        f"<blockquote>"
        f"<p>1. البوت هيأكدلك استلام الطلب</p>"
        f"<p>2. المطور هيراجع التحويل والسكرين</p>"
        f"<p>3. لو كل حاجة تمام → هيتم إضافة الرصيد فوراً</p>"
        f"<p>4. هتستلم إشعار: «{ce('party')} تم تفعيل VIP!»</p>"
        f"<p>5. رصيدك هيبقى 3 عمليات — ابدأ الحل!</p>"
        f"</blockquote>"
        f"<hr/>"
        f"<p><b>{ce('rocket')} إزاي تستخدم الرصيد؟</b></p>"
        f"<ol>"
        f"<li>اضغط «{ce('home')} القائمة الرئيسية»</li>"
        f"<li>اختار المادة اللي عايز تحلها</li>"
        f"<li>اكتب كود الطالب + كلمة المرور</li>"
        f"<li>اضغط «{ce('rocket')} بدء الحل التلقائي»</li>"
        f"</ol>"
        f"<p>{ce('warning_alert')} <b>كل ضغطة على «بدء الحل» = خصم عملية</b></p>"
        f"<hr/>"
        f"<p><b>{ce('phone')} للتواصل والدعم</b></p>"
        f"<blockquote>"
        f"<p>{ce('smile')} المطور: {DEV_CHANNEL_USERNAME} / @V_1001_V</p>"
        f"<p>{ce('speech')} قناة المطور: {DEV_CHANNEL_USERNAME}</p>"
        f"<p>{ce('shield')} قناة الثقة: {PROOF_CHANNEL_USERNAME}</p>"
        f"</blockquote>"
        f"<hr/>"
        f"<p><b>{ce('fire')} Kirio Bot — VIP {ce('rocket')} ابدأ الآن من /start</b></p>"
    )
    rows = [
        RichMessageRow([RichMessageButton("اشحن VIP الآن", callback_data="subscribe_now", style=ButtonStyle.SUCCESS, icon=E["money"])]),
        RichMessageRow([RichMessageButton("رجوع", callback_data="main_menu", style=ButtonStyle.PRIMARY, icon=E["home"])]),
    ]
    await send_rich_msg(chat_id, text, rows, edit_message_id=edit_message_id)

# ==========================================
# ⚠️ تنبيه
# ==========================================
async def send_warning_alert(chat_id, edit_message_id=None):
    text = (
        f"<p><b><mark>{ce('warning_alert')} تنبيه هام جداً</mark></b></p>"
        f"<blockquote>"
        f"<p>{ce('warning_alert')} <b>تأكد من حسابك على المنصة قبل الحل داخل البوت</b></p>"
        f"<p>{ce('siren')} <b>البوت غير مسؤول عن أي أخطاء في حسابك على المنصة</b></p>"
        f"</blockquote>"
        f"<hr/>"
        f"<p>{ce('info')} <b>قبل ما تبدأ الحل، اتأكد إن:</b></p>"
        f"<ol>"
        f"<li>كود الطالب صح 100%</li>"
        f"<li>كلمة المرور صح</li>"
        f"<li>الحساب مفتوح ومش محظور على المنصة</li>"
        f"<li>مفيش امتحانات شغالة وقت الحل</li>"
        f"</ol>"
        f"<hr/>"
        f"<p>{ce('shield_check')} <b>بمجرد ضغطك على «بدء الحل»:</b></p>"
        f"<blockquote>"
        f"<p>• العملية هتتخصم من رصيدك</p>"
        f"<p>• لو البيانات غلط، العملية مش هترجع</p>"
        f"<p>• تأكد من البيانات قبل الضغط</p>"
        f"</blockquote>"
        f"<hr/>"
        f"<p>{ce('smile')} <b>لو محتاج مساعدة، تواصل مع المطور:</b> {DEV_CHANNEL_USERNAME}</p>"
    )
    rows = [
        RichMessageRow([RichMessageButton("فهمت، متابعة", callback_data="main_menu", style=ButtonStyle.SUCCESS, icon=E["check"])]),
        RichMessageRow([RichMessageButton("قناة المطور", url=DEV_CHANNEL_URL, style=ButtonStyle.PRIMARY, icon=E["speech"])]),
    ]
    await send_rich_msg(chat_id, text, rows, edit_message_id=edit_message_id)

# ==========================================
# 📞 الدعم
# ==========================================
async def send_support(chat_id, edit_message_id=None):
    text = (
        f"<p><b><mark>{ce('phone')} الدعم الفني</mark></b></p>"
        f"<blockquote>"
        f"<p>{ce('smile')} <b>المطور:</b> @V_1001_V</p>"
        f"<p>{ce('speech')} <b>قناة المطور:</b> {DEV_CHANNEL_USERNAME}</p>"
        f"<p>{ce('shield')} <b>قناة الثقة:</b> {PROOF_CHANNEL_USERNAME}</p>"
        f"</blockquote>"
        f"<p>{ce('info')} <b>تواصل معنا في أي وقت للدعم الفني أو الاستفسارات</b></p>"
    )
    rows = [
        RichMessageRow([RichMessageButton("المطور", url=DEV_ACCOUNT_URL, style=ButtonStyle.SUCCESS, icon=E["smile"])]),
        RichMessageRow([RichMessageButton("رجوع", callback_data="main_menu", style=ButtonStyle.PRIMARY, icon=E["home"])]),
    ]
    await send_rich_msg(chat_id, text, rows, edit_message_id=edit_message_id)

# ==========================================
# 🏫 منصة Qureo — المدارس
# ==========================================
async def send_qureo_schools(chat_id, edit_message_id=None):
    text = (
        f"<p><b><mark>{ce('book')} منصة Qureo — اختر نوع المدرسة</mark></b></p>"
        f"<blockquote>"
        f"<p>{ce('info')} البوت بيدعم كل الأنواع:</p>"
        f"<p>⚙️ ثانوي فني | 🏫 عام | 🎓 بكالوريا | 🌐 لغات</p>"
        f"<p>🏭 صناعة | 💼 تجارة | 🌾 زراعة | 🏨 فندقي | 🕌 أزهر</p>"
        f"</blockquote>"
        f"<p>{ce('down')} <b>اختر نوع مدرستك:</b></p>"
    )
    rows = get_qureo_schools_rows()
    await send_rich_msg(chat_id, text, rows, edit_message_id=edit_message_id)


async def send_qureo_grades(chat_id, school_key, edit_message_id=None):
    school = SCHOOL_TYPES.get(school_key, {})
    text = (
        f"<p><b><mark>{ce('school')} {school.get('label','المدرسة')} — اختر الصف</mark></b></p>"
        f"<blockquote><p>{ce('medal1')} البوت بيدعم أولى وتانية ثانوي</p></blockquote>"
        f"<p>{ce('down')} <b>اختر صفك:</b></p>"
    )
    rows = get_qureo_grades_rows(school_key)
    await send_rich_msg(chat_id, text, rows, edit_message_id=edit_message_id)


async def send_qureo_subjects(chat_id, school_key, grade_key, edit_message_id=None):
    school = SCHOOL_TYPES.get(school_key, {})
    grade = GRADES.get(grade_key, {})
    text = (
        f"<p><b><mark>{ce('book')} {school.get('label','')} — {grade.get('label','')}</mark></b></p>"
        f"<blockquote><p>{ce('flash')} <b>اختر المادة اللي عايز تحلها:</b></p></blockquote>"
    )
    rows = get_qureo_subjects_rows(school_key, grade_key)
    await send_rich_msg(chat_id, text, rows, edit_message_id=edit_message_id)

# ELKING SEIF| t.me/V_1001_V| ELKING_HA

# ==========================================
# 🚀 أوامر البوت
# ==========================================
async def cmd_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    cid = update.effective_chat.id
    if DB.get("banned", {}).get(str(cid)):
        await send_rich_msg(cid, f"<p>{ce('siren')} أنت محظور من استخدام البوت.</p>")
        return
    if cid not in DB["users"]:
        DB["users"].append(cid)
        save_db(DB)
    if not await check_sub(context.bot, cid):
        await send_sub_msg(cid, context)
        return
    if get_credits(cid) <= 0 and cid != OWNER_ID:
        await send_packages_screen(cid)
        return
    await _send_welcome(cid, context, update.effective_user.first_name)

async def cmd_cancel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    cid = update.effective_chat.id
    USERS[cid] = {"running": False}
    if USERS.get(cid, {}).get("payment_step"):
        USERS[cid].pop("payment_step", None)
        USERS[cid].pop("payment_data", None)
    await send_rich_msg(cid, f"<p>{ce('check')} تم الإلغاء.</p>")

async def cmd_admin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    cid = update.effective_chat.id
    if cid != OWNER_ID:
        await send_rich_msg(cid, f"<p>{ce('siren')} هذا الأمر للمطور فقط.</p>")
        return
    s = get_stats()
    text = (
        f"<p><b><mark>{ce('crown')} لوحة تحكم المطور</mark></b></p>"
        f"<blockquote>"
        f"<p>{ce('chart')} <b>الإحصائيات العامة:</b></p>"
        f"<p>{ce('eyes')} المستخدمين: <code>{s['total_users']}</code></p>"
        f"<p>{ce('check')} عمليات ناجحة: <code>{s['success']}</code></p>"
        f"<p>{ce('cross')} عمليات فاشلة: <code>{s['failed']}</code></p>"
        f"<p>{ce('lock')} محظورين: <code>{s['banned']}</code></p>"
        f"<p>{ce('clock')} طلبات معلقة: <code>{s['pending']}</code></p>"
        f"<p>{ce('money')} الإيراد: <code>{s['rev_total']} ج</code></p>"
        f"</blockquote>"
        f"<p>{ce('info')} <b>اختر الإجراء المطلوب:</b></p>"
    )
    rows = get_admin_keyboard_rows()
    await send_rich_msg(cid, text, rows)

# ELKING SEIF| t.me/V_1001_V| ELKING_HA

# ==========================================
# 🧠 استقبال الأزرار
# ==========================================
async def cb_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    cid = q.message.chat.id
    mid = q.message.message_id
    user_id = q.from_user.id

    # التحقق من الاشتراك
    if q.data == "check_sub":
        if await check_sub(context.bot, cid):
            await q.answer("تم التحقق بنجاح!")
            try: await q.message.delete()
            except: pass
            if get_credits(cid) <= 0 and cid != OWNER_ID:
                await send_packages_screen(cid)
            else:
                await _send_welcome(cid, context, q.from_user.first_name)
        else:
            await q.answer("أنت لم تشترك في القنوات بعد!", show_alert=True)
        return

    if not await check_sub(context.bot, cid):
        await q.answer("اشترك في القنوات أولاً!", show_alert=True)
        return

    if cid not in USERS: USERS[cid] = {"running": False}

    # ========== اختيار الباقات ==========
    if q.data.startswith("pkg_"):
        pid = q.data.replace("pkg_", "")
        pkg = get_package(pid)
        await q.answer(pkg["label"])
        await send_payment_screen(cid, pid, edit_message_id=mid)
        return

    if q.data == "subscribe_now":
        await q.answer("اختر باقة")
        await send_packages_screen(cid, edit_message_id=mid)
        return

    # ========== دليل الدفع والتنبيه والدعم ==========
    if q.data == "payment_guide":
        await q.answer("دليل الدفع")
        await send_payment_guide(cid, edit_message_id=mid)
        return

    if q.data == "warning_alert":
        await q.answer("تنبيه")
        await send_warning_alert(cid, edit_message_id=mid)
        return

    if q.data == "support":
        await q.answer("الدعم")
        await send_support(cid, edit_message_id=mid)
        return

    # ========== منصة Qureo — المدارس ==========
    if q.data == "qureo_schools":
        await q.answer("نوع المدرسة")
        await send_qureo_schools(cid, edit_message_id=mid)
        return

    if q.data.startswith("qs_"):
        school_key = q.data.replace("qs_", "")
        if school_key not in SCHOOL_TYPES:
            await q.answer("نوع مدرسة غير معروف", show_alert=True); return
        await q.answer(SCHOOL_TYPES[school_key]["label"])
        await send_qureo_grades(cid, school_key, edit_message_id=mid)
        return

    if q.data.startswith("qg_"):
        parts = q.data.replace("qg_", "").split("_")
        if len(parts) != 2:
            await q.answer("بيانات ناقصة", show_alert=True); return
        school_key, grade_key = parts
        if school_key not in SCHOOL_TYPES or grade_key not in GRADES:
            await q.answer("بيانات غير معروفة", show_alert=True); return
        await q.answer(GRADES[grade_key]["label"])
        await send_qureo_subjects(cid, school_key, grade_key, edit_message_id=mid)
        return

    if q.data.startswith("qsub_"):
        parts = q.data.replace("qsub_", "").split("_")
        if len(parts) != 4:
            await q.answer("بيانات ناقصة", show_alert=True); return
        school_key, grade_key, kw, plat = parts
        if kw not in ("javascript", "python", "spx"):
            await q.answer("مادة غير مدعومة", show_alert=True); return

        if plat == "spx":
            # الثقافة المالية — منصة SPX
            USERS[cid] = {"running": False, "platform": "spx"}
            label = f"الثقافة المالية ({SCHOOL_TYPES[school_key]['label']} - {GRADES[grade_key]['label']})"
            await q.answer("الثقافة المالية")
            text = (
                f"<p><b><mark>{ce('money')} {label}</mark></b></p>"
                f"<blockquote><p>{ce('eyes')} <b>أرسل كود الطالب:</b></p>"
                f"<p>{ce('info')} /cancel للإلغاء</p></blockquote>"
            )
            await send_rich_msg(cid, text, edit_message_id=mid)
            return

        # Qureo — JavaScript أو Python
        label = f"{kw.capitalize()} ({SCHOOL_TYPES[school_key]['label']} - {GRADES[grade_key]['label']})"
        USERS[cid] = {
            "running": False,
            "platform": "python_2" if plat == "python" else "js_2",
            "q_subject_kw": kw,
            "q_label": label,
            "q_school": school_key,
            "q_grade": grade_key,
        }
        await q.answer(f"حل {kw}")
        text = (
            f"<p><b><mark>{ce('flash')} {label}</mark></b></p>"
            f"<blockquote><p>{ce('eyes')} <b>أرسل كود الطالب:</b></p>"
            f"<p>{ce('info')} /cancel للإلغاء</p></blockquote>"
        )
        await send_rich_msg(cid, text, edit_message_id=mid)
        return

    # فحص الرصيد للخدمات (ما عدا استثناءات)
    exempt = ("check_payment", "cancel_payment", "subscribe_now", "pkg_",
              "pay_", "my_balance", "admin_", "main_menu", "cat_lang",
              "grade_", "sel_", "check_sub", "quick_confirm_", "quick_reject_",
              "payment_guide", "warning_alert", "support",
              "qureo_schools", "qs_", "qg_", "qsub_")
    if not any(q.data.startswith(p) or q.data == p for p in exempt):
        if cid != OWNER_ID and get_credits(cid) <= 0:
            await q.answer("رصيدك صفر! اشحن أولاً.", show_alert=True)
            await send_no_credits(cid, edit_message_id=mid)
            return

    # ========== بدء الدفع ==========
    if q.data.startswith("pay_"):
        pid = q.data.replace("pay_", "")
        USERS[cid]["payment_step"] = "awaiting_name"
        USERS[cid]["payment_data"] = {"package_id": pid}
        await q.answer("يلا نبدأ")
        text = (
            f"<p><b><mark>{ce('eyes')} الخطوة 1/3: اسم المحوّل</mark></b></p>"
            f"<blockquote>"
            f"<p>اكتب <b>اسم الرقم اللي حوّلت منه</b></p>"
            f"<p>(الاسم اللي على المحفظة)</p>"
            f"<p>مثال: <i>أحمد محمد</i></p>"
            f"</blockquote>"
            f"<p>{ce('info')} /cancel للإلغاء</p>"
        )
        await send_rich_msg(cid, text, edit_message_id=mid)
        return

    if q.data == "cancel_payment":
        if str(cid) in DB["pending_payments"]:
            del DB["pending_payments"][str(cid)]
            save_db(DB)
        USERS[cid].pop("payment_step", None)
        USERS[cid].pop("payment_data", None)
        await q.answer("تم إلغاء الطلب")
        await send_packages_screen(cid, edit_message_id=mid)
        return

    if q.data == "my_balance":
        await q.answer("رصيدك")
        c = get_credits(cid)
        text = (
            f"<p><b><mark>{ce('diamond')} رصيدك الحالي</mark></b></p>"
            f"<blockquote><p>العمليات المتبقية: <code>{c}</code></p></blockquote>"
        )
        rows = [
            RichMessageRow([RichMessageButton("اشحن المزيد", callback_data="subscribe_now", style=ButtonStyle.SUCCESS, icon=E["money"])]),
            RichMessageRow([RichMessageButton("رجوع", callback_data="main_menu", style=ButtonStyle.PRIMARY, icon=E["home"])]),
        ]
        await send_rich_msg(cid, text, rows, edit_message_id=mid)
        return

    # ========== أزرار الأدمن السريعة ==========
    if q.data.startswith("quick_confirm_"):
        if user_id != OWNER_ID:
            await q.answer("للمطور فقط!", show_alert=True); return
        uid = q.data.replace("quick_confirm_", "")
        pending = DB["pending_payments"].get(uid)
        credits_to_add = pending.get("credits", CREDITS_PER_PACK) if pending else CREDITS_PER_PACK
        if confirm_payment(uid):
            await q.answer("تم التأكيد!")
            try: await send_sub_activated(uid, credits_to_add)
            except: pass
            await q.message.edit_text(f"<p>{ce('check')} تم تأكيد شحن <code>{mask_id(uid)}</code> (+{credits_to_add})</p>")
        else:
            await q.answer("لا يوجد طلب معلق", show_alert=True)
        return

    if q.data.startswith("quick_reject_"):
        if user_id != OWNER_ID:
            await q.answer("للمطور فقط!", show_alert=True); return
        uid = q.data.replace("quick_reject_", "")
        if reject_payment(uid):
            await q.answer("تم الرفض")
            try:
                await send_rich_msg(uid,
                    f"<p><b>{ce('cross')} تم رفض طلب الشحن</b></p>"
                    f"<blockquote><p>تواصل مع المطور للتأكد من سبب الرفض.</p></blockquote>",
                    [RichMessageRow([RichMessageButton("المطور", url=DEV_ACCOUNT_URL, style=ButtonStyle.PRIMARY, icon=E["smile"])])])
            except: pass
            await q.message.edit_text(f"<p>{ce('cross')} تم رفض طلب <code>{mask_id(uid)}</code></p>")
        else:
            await q.answer("لا يوجد طلب معلق", show_alert=True)
        return

    # ========== لوحة التحكم ==========
    if q.data.startswith("admin_"):
        if user_id != OWNER_ID:
            await q.answer("للمطور فقط!", show_alert=True)
            return

        if q.data == "admin_panel":
            await q.answer("لوحة التحكم")
            s = get_stats()
            text = (
                f"<p><b><mark>{ce('crown')} لوحة تحكم المطور</mark></b></p>"
                f"<blockquote>"
                f"<p>{ce('chart')} <b>الإحصائيات العامة:</b></p>"
                f"<p>{ce('eyes')} المستخدمين: <code>{s['total_users']}</code></p>"
                f"<p>{ce('check')} عمليات ناجحة: <code>{s['success']}</code></p>"
                f"<p>{ce('cross')} عمليات فاشلة: <code>{s['failed']}</code></p>"
                f"<p>{ce('lock')} محظورين: <code>{s['banned']}</code></p>"
                f"<p>{ce('clock')} طلبات معلقة: <code>{s['pending']}</code></p>"
                f"<p>{ce('money')} الإيراد: <code>{s['rev_total']} ج</code></p>"
                f"</blockquote>"
                f"<p>{ce('info')} <b>اختر الإجراء المطلوب:</b></p>"
            )
            rows = get_admin_keyboard_rows()
            await send_rich_msg(cid, text, rows, edit_message_id=mid)
            return

        if q.data == "admin_stats":
            s = get_stats()
            text = (
                f"<p><b><mark>{ce('chart')} الإحصائيات الشاملة</mark></b></p>"
                f"<blockquote>"
                f"<p>{ce('eyes')} <b>المستخدمين:</b> <code>{s['total_users']}</code></p>"
                f"<p>{ce('diamond')} <b>عندهم رصيد:</b> <code>{s['users_with_credits']}</code></p>"
                f"<p>{ce('lock')} <b>محظورين:</b> <code>{s['banned']}</code></p>"
                f"<p>{ce('clock')} <b>طلبات معلقة:</b> <code>{s['pending']}</code></p>"
                f"<hr/>"
                f"<p>{ce('check')} <b>عمليات ناجحة:</b> <code>{s['success']}</code></p>"
                f"<p>{ce('cross')} <b>عمليات فاشلة:</b> <code>{s['failed']}</code></p>"
                f"<p>{ce('clock')} <b>إجمالي وقت الحل:</b> {fmt_duration(s['seconds'])}</p>"
                f"<hr/>"
                f"<p>{ce('money')} <b>إجمالي المدفوعات:</b> <code>{s['rev_total']} ج</code></p>"
                f"<p>{ce('cal')} <b>اليوم:</b> <code>{s['rev_today']} ج</code> ({s['sales_today']} عملية)</p>"
                f"<p>{ce('refresh')} <b>الأسبوع:</b> <code>{s['rev_week']} ج</code> ({s['sales_week']} عملية)</p>"
                f"<p>{ce('chart')} <b>الشهر:</b> <code>{s['rev_month']} ج</code> ({s['sales_month']} عملية)</p>"
                f"<hr/>"
                f"<p>{ce('diamond')} <b>إجمالي الأرصدة:</b> <code>{s['credits_total']}</code> عملية</p>"
                f"<p>{ce('cal')} <b>التاريخ:</b> {datetime.now().strftime('%Y-%m-%d %H:%M')}</p>"
                f"</blockquote>"
            )
            rows = [RichMessageRow([RichMessageButton("رجوع", callback_data="admin_panel", style=ButtonStyle.PRIMARY, icon=E["down"])])]
            await send_rich_msg(cid, text, rows, edit_message_id=mid)
            await q.answer("تم")
            return

        if q.data == "admin_finance":
            s = get_stats()
            text = (
                f"<p><b><mark>{ce('money')} التقارير المالية</mark></b></p>"
                f"<table>"
                f"<tr><th>الفترة</th><th>المبيعات</th><th>الإيراد</th></tr>"
                f"<tr><td>{ce('cal')} اليوم</td><td>{s['sales_today']}</td><td>{s['rev_today']} ج</td></tr>"
                f"<tr><td>{ce('refresh')} الأسبوع</td><td>{s['sales_week']}</td><td>{s['rev_week']} ج</td></tr>"
                f"<tr><td>{ce('chart')} الشهر</td><td>{s['sales_month']}</td><td>{s['rev_month']} ج</td></tr>"
                f"<tr><td>{ce('trophy')} الإجمالي</td><td>{s['sales_total']}</td><td>{s['rev_total']} ج</td></tr>"
                f"</table>"
            )
            rows = [RichMessageRow([RichMessageButton("رجوع", callback_data="admin_panel", style=ButtonStyle.PRIMARY, icon=E["down"])])]
            await send_rich_msg(cid, text, rows, edit_message_id=mid)
            await q.answer("التقارير")
            return

        if q.data == "admin_users":
            users = DB.get("users", [])[-20:]
            if not users:
                text = f"<p>{ce('info')} لا يوجد مستخدمين.</p>"
            else:
                lines = ""
                for u in users:
                    lines += f"<p>{ce('eyes')} <code>{u}</code> - {ce('diamond')} {get_credits(u)}</p>"
                text = f"<p><b><mark>{ce('eyes')} آخر 20 مستخدم</mark></b></p><blockquote>{lines}</blockquote>"
            rows = [RichMessageRow([RichMessageButton("رجوع", callback_data="admin_panel", style=ButtonStyle.PRIMARY, icon=E["down"])])]
            await send_rich_msg(cid, text, rows, edit_message_id=mid)
            await q.answer("المستخدمين")
            return

        if q.data == "admin_payment_logs":
            logs = DB.get("payment_logs", [])[-20:]
            if not logs:
                text = f"<p>{ce('info')} لا توجد مدفوعات.</p>"
            else:
                lines = ""
                for x in logs:
                    dt = datetime.fromtimestamp(x.get('confirmed_at',0)).strftime('%m-%d %H:%M')
                    lines += f"<p>{ce('eyes')} <code>{x.get('user_id','?')}</code> | {ce('money')} {x.get('amount',0)}ج | {ce('diamond')} {x.get('credits',0)} | {ce('cal')} {dt}</p>"
                text = f"<p><b><mark>{ce('chart')} سجل المدفوعات</mark></b></p><blockquote>{lines}</blockquote>"
            rows = [RichMessageRow([RichMessageButton("رجوع", callback_data="admin_panel", style=ButtonStyle.PRIMARY, icon=E["down"])])]
            await send_rich_msg(cid, text, rows, edit_message_id=mid)
            await q.answer("السجل")
            return

        if q.data == "admin_broadcast":
            await q.answer("إذاعة")
            context.user_data["admin_action"] = "broadcast"
            text = f"<p>{ce('speech')} <b>أرسل الرسالة الآن ليتم إرسالها لجميع المستخدمين:</b></p>"
            await send_rich_msg(cid, text, edit_message_id=mid)
            return

        if q.data == "admin_ban":
            await q.answer("حظر")
            context.user_data["admin_action"] = "ban"
            text = f"<p>{ce('lock')} <b>أرسل ID المستخدم لحظره:</b></p>"
            await send_rich_msg(cid, text, edit_message_id=mid)
            return

        if q.data == "admin_unban":
            await q.answer("فك حظر")
            context.user_data["admin_action"] = "unban"
            text = f"<p>{ce('check')} <b>أرسل ID المستخدم لفك الحظر:</b></p>"
            await send_rich_msg(cid, text, edit_message_id=mid)
            return

        if q.data == "admin_confirm_pay":
            await q.answer("تأكيد")
            context.user_data["admin_action"] = "confirm_pay"
            text = f"<p>{ce('money')} <b>أرسل ID المستخدم اللي دفع:</b></p>"
            await send_rich_msg(cid, text, edit_message_id=mid)
            return

        if q.data == "admin_grant_credits":
            await q.answer("منح")
            context.user_data["admin_action"] = "grant_credits"
            text = f"<p>{ce('plus')} <b>أرسل:</b> <code>ID عدد_العمليات</code>\nمثال: <code>123456789 4</code></p>"
            await send_rich_msg(cid, text, edit_message_id=mid)
            return

        if q.data == "admin_remove_credits":
            await q.answer("خصم")
            context.user_data["admin_action"] = "remove_credits"
            text = f"<p>{ce('trash')} <b>أرسل:</b> <code>ID عدد_العمليات</code> للخصم</p>"
            await send_rich_msg(cid, text, edit_message_id=mid)
            return

        if q.data == "admin_pending_pays":
            await q.answer("الطلبات")
            pendings = DB.get("pending_payments", {})
            if not pendings:
                text = f"<p>{ce('info')} لا توجد طلبات معلقة.</p>"
            else:
                lines = ""
                for uid, p in pendings.items():
                    dt = datetime.fromtimestamp(p["created_at"]).strftime("%Y-%m-%d %H:%M")
                    pkg_id = p.get("package_id", "p1")
                    pkg = get_package(pkg_id)
                    lines += f"<p>{ce('eyes')} <code>{uid}</code> | {ce('money')} {p['amount']}ج | {ce('diamond')} {p.get('credits')} | {ce('cal')} {dt} | {pkg['badge']}</p>"
                text = f"<p><b><mark>{ce('clock')} طلبات الشحن المعلقة</mark></b></p><blockquote>{lines}</blockquote>"
            rows = [RichMessageRow([RichMessageButton("رجوع", callback_data="admin_panel", style=ButtonStyle.PRIMARY, icon=E["down"])])]
            await send_rich_msg(cid, text, rows, edit_message_id=mid)
            return

    # ========== القائمة الرئيسية ==========
    if q.data == "main_menu":
        await q.answer("القائمة")
        await _send_welcome(cid, context, q.from_user.first_name)
        return

    if q.data == "cat_lang":
        await q.answer("اختر المرحلة")
        text = (
            f"<p><b><mark>{ce('book')} اختر المرحلة</mark></b></p>"
            f"<blockquote><p>{ce('flash')} <b>لغات (برمجة):</b> JavaScript / Python</p></blockquote>"
            f"<p>{ce('down')} <b>اختر من الأزرار أدناه:</b></p>"
        )
        rows = get_langs_keyboard_rows()
        await send_rich_msg(cid, text, rows, edit_message_id=mid)
        return

    if q.data == "grade_1":
        USERS[cid] = {"running": False, "platform": "js_1"}
        await q.answer("أولى ثانوي")
        text = (
            f"<p><b><mark>{ce('medal3')} حل أولى ثانوي</mark></b></p>"
            f"<blockquote><p>{ce('flash')} <b>أرسل كود الطالب:</b></p>"
            f"<p>{ce('info')} /cancel للإلغاء</p></blockquote>"
        )
        await send_rich_msg(cid, text, edit_message_id=mid)
        return

    if q.data == "grade_2":
        await q.answer("ثانية ثانوي")
        text = (
            f"<p><b><mark>{ce('medal2')} حل ثانية ثانوي</mark></b></p>"
            f"<blockquote><p>{ce('book')} <b>اختر المادة:</b></p></blockquote>"
        )
        rows = get_grade2_subjects_keyboard_rows()
        await send_rich_msg(cid, text, rows, edit_message_id=mid)
        return

    if q.data == "sel_js_2":
        USERS[cid] = {"running": False, "platform": "js_2"}
        await q.answer("JavaScript")
        text = (
            f"<p><b><mark>{ce('flash')} JavaScript (ثانية ثانوي)</mark></b></p>"
            f"<blockquote><p>{ce('eyes')} <b>أرسل كود الطالب:</b></p>"
            f"<p>{ce('info')} /cancel للإلغاء</p></blockquote>"
        )
        await send_rich_msg(cid, text, edit_message_id=mid)
        return

    if q.data == "sel_python_2":
        USERS[cid] = {"running": False, "platform": "python_2"}
        await q.answer("Python")
        text = (
            f"<p><b><mark>{ce('flash')} Python (ثانية ثانوي)</mark></b></p>"
            f"<blockquote><p>{ce('eyes')} <b>أرسل كود الطالب:</b></p>"
            f"<p>{ce('info')} /cancel للإلغاء</p></blockquote>"
        )
        await send_rich_msg(cid, text, edit_message_id=mid)
        return

    if q.data == "sel_spx":
        USERS[cid] = {"running": False, "platform": "spx"}
        await q.answer("الثقافة المالية")
        text = (
            f"<p><b><mark>{ce('money')} الثقافة المالية</mark></b></p>"
            f"<blockquote><p>{ce('eyes')} <b>أرسل كود الطالب:</b></p>"
            f"<p>{ce('info')} /cancel للإلغاء</p></blockquote>"
        )
        await send_rich_msg(cid, text, edit_message_id=mid)
        return

    # ========== بدء الحل ==========
    if q.data == "start_solve":
        u = USERS.get(cid, {})
        if not u.get("platform") or not u.get("login_id") or not u.get("password"):
            await q.answer("البيانات ناقصة!", show_alert=True); return
        if u.get("running"):
            await q.answer("الحل شغال بالفعل!", show_alert=True); return
        if cid != OWNER_ID and not use_credit(cid):
            await q.answer("رصيدك صفر! اشحن أولاً.", show_alert=True)
            await send_no_credits(cid, edit_message_id=mid)
            return
        u["running"] = True
        await q.answer("بدأ الحل!")
        text = (
            f"<p><b><mark>{ce('flash')} جاري البدء...</mark></b></p>"
            f"<blockquote>"
            f"<p>{ce('clock')} <b>يرجى الانتظار، سيتم إعلامك عند الانتهاء.</b></p>"
            f"<p>{ce('diamond')} <b>رصيدك المتبقي:</b> <code>{get_credits(cid)}</code></p>"
            f"</blockquote>"
        )
        await send_rich_msg(cid, text, edit_message_id=mid)
        plat = u["platform"]
        args = (cid, mid, u["login_id"], u["password"], context.application)
        q_kw = u.get("q_subject_kw")
        q_label = u.get("q_label", "")
        if q_kw:
            threading.Thread(target=lambda: run_qureo_sync(args, q_kw, q_label), daemon=True).start()
        elif plat == "js_1":
            threading.Thread(target=lambda: run_qureo_sync(args, "javascript", "JavaScript (أولى ثانوي)"), daemon=True).start()
        elif plat == "js_2":
            threading.Thread(target=lambda: run_qureo_sync(args, "javascript", "JavaScript (ثانية ثانوي)"), daemon=True).start()
        elif plat == "python_2":
            threading.Thread(target=lambda: run_qureo_sync(args, "python", "Python (ثانية ثانوي)"), daemon=True).start()
        elif plat == "spx":
            threading.Thread(target=lambda: run_spx_sync(args), daemon=True).start()
        return

# ELKING SEIF| t.me/V_1001_V| ELKING_HA

def run_qureo_sync(args, kw, label):
    cid, mid, sid, pw, app = args
    try:
        c = QureoClient()
        c.login(sid, pw)
        course = c.find_course(kw)
        if not course:
            _sync_edit_rich(app, cid, mid, f"<p>{ce('cross')} المادة ({html.escape(label)}) غير موجودة في حسابك.</p>")
            if cid in USERS: USERS[cid]["running"] = False
            return
        c.run_course(course, label, cid, mid, app)
    except Exception as e:
        logger.error(f"Qureo error: {e}")
        _sync_edit_rich(app, cid, mid, f"<p>{ce('cross')} حدث خطأ أثناء الحل.</p>")
        if cid in USERS: USERS[cid]["running"] = False

def run_spx_sync(args):
    cid, mid, sid, pw, app = args
    try:
        c = SPXClient()
        c.login(sid, pw)
        c.run_all(cid, mid, app)
    except Exception as e:
        logger.error(f"SPX error: {e}")
        _sync_edit_rich(app, cid, mid, f"<p>{ce('cross')} حدث خطأ في الثقافة المالية.</p>")
        if cid in USERS: USERS[cid]["running"] = False

# ELKING SEIF| t.me/V_1001_V| ELKING_HA

# ==========================================
# 🆔 استقبال النصوص
# ==========================================
async def msg_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    cid = update.effective_chat.id
    txt = (update.message.text or "").strip()

    if txt.startswith("/"): return

    # خطوات الدفع
    if USERS.get(cid, {}).get("payment_step"):
        step = USERS[cid]["payment_step"]
        pdata = USERS[cid].get("payment_data", {})

        if step == "awaiting_name":
            if len(txt) < 3:
                await send_rich_msg(cid, f"<p>{ce('warning')} الاسم قصير جداً! اكتب الاسم كامل.</p>")
                return
            pdata["sender_name"] = txt
            USERS[cid]["payment_data"] = pdata
            USERS[cid]["payment_step"] = "awaiting_number"
            text = (
                f"<p><b><mark>{ce('flash')} الخطوة 2/3: رقم المحفظة</mark></b></p>"
                f"<blockquote><p>أرسل <b>رقم المحفظة</b> اللي حوّلت منه</p>"
                f"<p>مثال: <i>01012345678</i></p></blockquote>"
                f"<p>{ce('info')} /cancel للإلغاء</p>"
            )
            await send_rich_msg(cid, text)
            return

        if step == "awaiting_number":
            if not txt.isdigit() or len(txt) < 10:
                await send_rich_msg(cid, f"<p>{ce('warning')} رقم غير صحيح! اكتب 11 رقم.</p>")
                return
            pdata["sender_number"] = txt
            USERS[cid]["payment_data"] = pdata
            USERS[cid]["payment_step"] = "awaiting_screenshot"
            pkg = get_package(pdata.get("package_id", "p1"))
            text = (
                f"<p><b><mark>{ce('flash')} الخطوة 3/3: سكرين شوت التحويل</mark></b></p>"
                f"<blockquote>"
                f"<p>ابعت <b>سكرين شوت التحويل</b> من فودافون كاش</p>"
                f"<p>{ce('warning')} <b>يجب أن يكون السكرين واضح ويظهر:</b></p>"
                f"<p>• المبلغ ({pkg['price']}ج)</p>"
                f"<p>• الرقم المُحوَّل له</p>"
                f"<p>• التاريخ والوقت</p>"
                f"</blockquote>"
                f"<p>{ce('info')} /cancel للإلغاء</p>"
            )
            await send_rich_msg(cid, text)
            return

    # أوامر الأدمن
    admin_action = context.user_data.get("admin_action")
    if admin_action and cid == OWNER_ID:
        if admin_action == "broadcast":
            context.user_data["admin_action"] = None
            users = DB.get("users", [])
            sent = 0
            for u in users:
                try:
                    await send_rich_msg(u, f"<p><b>{ce('speech')} إعلان إداري:</b></p><blockquote><p>{html.escape(txt)}</p></blockquote>")
                    sent += 1
                    await asyncio.sleep(0.05)
                except: pass
            await send_rich_msg(cid, f"<p>{ce('check')} <b>تم الإذاعة!</b></p><blockquote><p>نجح: <code>{sent}</code> | فشل: <code>{len(users)-sent}</code></p></blockquote>")
            return
        if admin_action == "ban":
            context.user_data["admin_action"] = None
            if not txt.isdigit():
                await send_rich_msg(cid, f"<p>{ce('warning')} أرسل أيدي رقمي صحيح!</p>"); return
            DB["banned"][txt] = True
            save_db(DB)
            await send_rich_msg(cid, f"<p>{ce('lock')} <b>تم الحظر</b></p><blockquote><p>الأيدي: <code>{mask_id(txt)}</code></p></blockquote>")
            return
        if admin_action == "unban":
            context.user_data["admin_action"] = None
            if not txt.isdigit():
                await send_rich_msg(cid, f"<p>{ce('warning')} أرسل أيدي رقمي صحيح!</p>"); return
            if txt in DB["banned"]:
                del DB["banned"][txt]
                save_db(DB)
                await send_rich_msg(cid, f"<p>{ce('check')} <b>تم فك الحظر</b></p><blockquote><p>الأيدي: <code>{mask_id(txt)}</code></p></blockquote>")
            else:
                await send_rich_msg(cid, f"<p>{ce('info')} هذا المستخدم غير محظور بالفعل.</p>")
            return
        if admin_action == "confirm_pay":
            context.user_data["admin_action"] = None
            if not txt.isdigit():
                await send_rich_msg(cid, f"<p>{ce('warning')} أرسل ID رقمي!</p>"); return
            if confirm_payment(txt):
                await send_rich_msg(cid, f"<p>{ce('check')} <b>تم تأكيد الشحن</b></p><blockquote><p>ID: <code>{mask_id(txt)}</code></p><p>الرصيد: <code>{get_credits(txt)}</code></p></blockquote>")
                try: await send_sub_activated(txt, CREDITS_PER_PACK)
                except: pass
            else:
                await send_rich_msg(cid, f"<p>{ce('warning')} لا يوجد طلب معلق لهذا المستخدم.</p>")
            return
        if admin_action == "grant_credits":
            context.user_data["admin_action"] = None
            parts = txt.split()
            if len(parts) != 2 or not parts[0].isdigit() or not parts[1].isdigit():
                await send_rich_msg(cid, f"<p>{ce('warning')} الصيغة: ID عدد_العمليات</p>"); return
            uid, n = parts[0], int(parts[1])
            add_credits(uid, n)
            await send_rich_msg(cid, f"<p>{ce('plus')} <b>تم منح {n} عملية</b></p><blockquote><p>ID: <code>{mask_id(uid)}</code></p><p>الرصيد: <code>{get_credits(uid)}</code></p></blockquote>")
            try: await send_sub_activated(uid, n)
            except: pass
            return
        if admin_action == "remove_credits":
            context.user_data["admin_action"] = None
            parts = txt.split()
            if len(parts) != 2 or not parts[0].isdigit() or not parts[1].isdigit():
                await send_rich_msg(cid, f"<p>{ce('warning')} الصيغة: ID عدد_العمليات</p>"); return
            uid, n = parts[0], int(parts[1])
            old, new = remove_credits(uid, n)
            await send_rich_msg(cid, f"<p>{ce('trash')} <b>تم خصم {n} من</b></p><blockquote><p>ID: <code>{mask_id(uid)}</code></p><p>قبل: <code>{old}</code> | بعد: <code>{new}</code></p></blockquote>")
            return

    # استقبال بيانات الحل
    if cid not in USERS or not USERS[cid].get("platform"): return
    if USERS[cid].get("running"): return

    if "login_id" not in USERS[cid]:
        USERS[cid]["login_id"] = txt
        text = (
            f"<p><b><mark>{ce('key')} كلمة المرور</mark></b></p>"
            f"<blockquote><p>أرسل كلمة المرور الآن:</p>"
            f"<p>{ce('info')} /cancel للإلغاء</p></blockquote>"
        )
        await send_rich_msg(cid, text)
        return

    USERS[cid]["password"] = txt
    try: await update.message.delete()
    except: pass
    text = (
        f"<p><b><mark>{ce('check')} تم حفظ البيانات</mark></b></p>"
        f"<blockquote>"
        f"<p>{ce('eyes')} <b>الكود:</b> <code>{mask_id(USERS[cid]['login_id'])}</code></p>"
        f"<p>{ce('key')} <b>الباسورد:</b> <code>{'*'*len(txt)}</code></p>"
        f"<p>{ce('diamond')} <b>رصيدك:</b> <code>{get_credits(cid)} عملية</code></p>"
        f"</blockquote>"
        f"<p>{ce('flash')} <b>اضغط على الزر أدناه لبدء الحل:</b></p>"
    )
    rows = [
        RichMessageRow([RichMessageButton("بدء الحل التلقائي", callback_data="start_solve", style=ButtonStyle.SUCCESS, icon=E["rocket"])]),
        RichMessageRow([RichMessageButton("القائمة الرئيسية", callback_data="main_menu", style=ButtonStyle.PRIMARY, icon=E["home"])])
    ]
    await send_rich_msg(cid, text, rows)

# ELKING SEIF| t.me/V_1001_V| ELKING_HA

# ==========================================
# 🖼️ استقبال الصور
# ==========================================
async def photo_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    cid = update.effective_chat.id
    if USERS.get(cid, {}).get("payment_step") != "awaiting_screenshot":
        return

    pdata = USERS[cid].get("payment_data", {})
    screenshot_file_id = update.message.photo[-1].file_id
    pdata["screenshot"] = screenshot_file_id
    pid = pdata.get("package_id", "p1")
    pkg = get_package(pid)

    create_payment_request(cid, pdata["sender_name"], pdata["sender_number"], pdata["screenshot"], pid)

    USERS[cid].pop("payment_step", None)
    USERS[cid].pop("payment_data", None)

    try:
        notif = (
            f"<p><b><mark>{ce('money')} طلب شحن VIP جديد</mark></b></p>"
            f"<blockquote>"
            f"<p>{ce('eyes')} <b>ID:</b> <code>{cid}</code></p>"
            f"<p>{ce('smile')} <b>اسم المستخدم:</b> {update.effective_user.first_name}</p>"
            f"<p>{ce('diamond')} <b>الباقة:</b> {pkg['badge']} {pkg['label']}</p>"
            f"<p>{ce('money')} <b>المبلغ:</b> <code>{pkg['price']} ج</code></p>"
            f"<p>{ce('flash')} <b>رصيد مطلوب:</b> <code>{pkg['credits']} عمليات</code></p>"
            f"<p>{ce('eyes')} <b>اسم المُحوِّل:</b> <code>{html.escape(pdata['sender_name'])}</code></p>"
            f"<p>{ce('flash')} <b>رقم المُحوِّل:</b> <code>{pdata['sender_number']}</code></p>"
            f"</blockquote>"
            f"<p>{ce('down')} <b>السكرين شوت ⬇️</b></p>"
        )
        await send_rich_msg(OWNER_ID, notif)
        await context.bot.send_photo(OWNER_ID, screenshot_file_id)
        kb = InlineKeyboardMarkup([[
            InlineKeyboardButton("تأكيد الشحن", callback_data=f"quick_confirm_{cid}", style="success", icon_custom_emoji_id=E["check"]),
            InlineKeyboardButton("رفض", callback_data=f"quick_reject_{cid}", style="danger", icon_custom_emoji_id=E["cross"])
        ]])
        await context.bot.send_message(OWNER_ID, f"<p>{ce('flash')} <b>اختر إجراء:</b></p>", reply_markup=kb, parse_mode="HTML")
    except Exception as e:
        logger.error(f"Notify error: {e}")

    text = (
        f"<p><b><mark>{ce('check')} تم استلام طلبك!</mark></b></p>"
        f"<blockquote>"
        f"<p>{ce('eyes')} <b>اسمك:</b> <code>{html.escape(pdata['sender_name'])}</code></p>"
        f"<p>{ce('flash')} <b>رقمك:</b> <code>{pdata['sender_number']}</code></p>"
        f"<p>{ce('diamond')} <b>الباقة:</b> {pkg['badge']} {pkg['label']}</p>"
        f"<hr/>"
        f"<p>{ce('clock')} <b>سيتم مراجعة التحويل وتأكيده خلال دقائق.</b></p>"
        f"<p>هتستلم إشعار لما يتم التفعيل {ce('check')}</p>"
        f"</blockquote>"
    )
    rows = [
        RichMessageRow([RichMessageButton("القائمة الرئيسية", callback_data="main_menu", style=ButtonStyle.PRIMARY, icon=E["home"])]),
    ]
    await send_rich_msg(cid, text, rows)

# ELKING SEIF| t.me/V_1001_V| ELKING_HA
# ==========================================
# 🚀 تشغيل البوت
# ==========================================
if __name__ == "__main__":
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", cmd_start))
    app.add_handler(CommandHandler("cancel", cmd_cancel))
    app.add_handler(CommandHandler("admin", cmd_admin))
    app.add_handler(CallbackQueryHandler(cb_handler))
    app.add_handler(MessageHandler(filters.PHOTO, photo_handler))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, msg_handler))

    print("ELKING SEIF | Bot is running — Full VIP Payment System with Qureo Schools")
    app.run_polling(allowed_updates=Update.ALL_TYPES)