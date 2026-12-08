# 𝙂𝙊𝙍𝘼 𝙏𝙂 𝘽𝙊𝙏 - 𝙐𝙇𝙏𝙄𝙈𝘼𝙏𝙀 𝙀𝘿𝙄𝙏𝙄𝙊𝙉 (RESTORED & OPTIMIZED)
import asyncio
import random
import threading
import time
from telegram import Update
from telegram.ext import Application, ContextTypes, MessageHandler, filters
import logging

logging.basicConfig(level=logging.WARNING)
logger = logging.getLogger(__name__)

# ============================================================
# CONFIGURATION
# ============================================================
OWNER_ID = 8779846069

BOT_TOKENS = [
    "8745899787:AAG6W8c0-xzwFrlSA522CGK4leFu_t10krw",
    "8939786473:AAELRiDHAcLyhDrSdtyQ91WsLyt_z9jZcTg",
    "8695893687:AAGQn0OACkLR6i9Huu2wohzKJjQZxDCabfc",
    "8071944026:AAFsj0ZjJpDeC3xWb7WjqTsdvNQEFb94yzA",
    "8323323350:AAEsn2nlhTz6GZv-uN1nVjddZitjsTuI1ck",
    "8720083051:AAE6vCOs1cp2xXTHpdE8ywfYwBJH4BnG9lY",
    "8806033290:AAFbhp5Dh-LxewHfzONrgPNWGfBzQkrVbu4",
    "8884215696:AAH-imqymb3wQ7W7WpENhyf9QaFRWuT6SDY",
    "8862499641:AAEXcMgzqi-ZmV0wbc4mO2nmuNTaaD_7EPk",
    "8762069264:AAHeIC_PgC6e3Waro7gEd3wQepDbFw5PK6k"
]

# ============================================================
# SANS TEXT CONVERSION MAPPING
# ============================================================
def to_sans(text: str) -> str:
    output = []
    for char in text:
        code = ord(char)
        if 65 <= code <= 90: # A-Z
            output.append(chr(0x1D5D4 + (code - 65)))
        elif 97 <= code <= 122: # a-z
            output.append(chr(0x1D5EE + (code - 97)))
        elif 48 <= code <= 57: # 0-9
            output.append(chr(0x1D7EC + (code - 48)))
        else:
            output.append(char)
    return "".join(output)

# ============================================================
# EMOJIS
# ============================================================
COUNTRY_EMOJIS = [
    "🇦🇫","🇦🇱","🇩🇿","🇦🇩","🇦🇴","🇦🇬","🇦🇷","🇦🇲","🇦🇺","🇦🇹",
    "🇦🇿","🇧🇸","🇧🇭","🇧🇩","🇧🇧","🇧🇾","🇧🇪","🇧🇿","🇧🇯","🇧🇹",
    "🇧🇴","🇧🇦","🇧🇼","🇧🇷","🇧🇳","🇧🇬","🇧🇫","🇧🇮","🇨🇻","🇰🇭",
    "🇨🇲","🇨🇦","🇨🇫","🇹🇩","🇨🇱","🇨🇳","🇨🇴","🇰🇲","🇨🇩","🇨🇬",
    "🇨🇷","🇭🇷","🇨🇺","🇨🇾","🇨🇿","🇩🇰","🇩🇯","🇩🇲","🇩🇴","🇪🇨",
    "🇪🇬","🇸🇻","🇬🇶","🇪🇷","🇪🇪","🇸🇿","🇪🇹","🇫🇯","🇫🇮","🇫🇷",
    "🇬🇦","🇬🇲","🇬🇪","🇩🇪","🇬🇭","🇬🇷","🇬🇩","🇬🇹","🇬🇳","🇬🇼",
    "🇬🇾","🇭🇹","🇭🇳","🇭🇺","🇮🇸","🇮🇳","🇮🇩","🇮🇷","🇮🇶","🇮🇪",
    "🇮🇱","🇮🇹","🇯🇲","🇯🇵","🇯🇴","🇰🇿","🇰🇪","🇰🇮","🇰🇵","🇰🇷",
    "🇰🇼","🇰🇬","🇱🇦","🇱🇻","🇱🇧","🇱🇸","🇱🇷","🇱🇾","🇱🇮","🇱🇹",
    "🇱🇺","🇲🇬","🇲🇼","🇲🇾","🇲🇻","🇲🇱","🇲🇹","🇲🇭","🇲🇷","🇲🇺",
    "🇲🇽","🇫🇲","🇲🇩","🇲🇨","🇲🇳","🇲🇪","🇲🇦","🇲🇿","🇲🇲","🇳🇦",
    "🇳🇷","🇳🇵","🇳🇱","🇳🇿","🇳🇮","🇳🇪","🇳🇬","🇲🇰","🇳🇴","🇴🇲",
    "🇵🇰","🇵🇼","🇵🇦","🇵🇬","🇵🇾","🇵🇪","🇵🇭","🇵🇱","🇵🇹","🇶🇦",
    "🇷🇴","🇷🇺","🇷🇼","🇰🇳","🇱🇨","🇻🇨","🇼🇸","🇸🇲","🇸🇹","🇸🇦",
    "🇸🇳","🇷🇸","🇸🇱","🇸🇬","🇸🇰","🇸🇮","🇸🇧","🇸🇴","🇿🇦","🇸🇸",
    "🇪🇸","🇱🇰","🇸🇩","🇸🇷","🇸🇪","🇨🇭","🇸🇾","🇹🇼","🇹🇯","🇹🇿",
    "🇹🇭","🇹🇱","🇹🇬","🇹🇴","🇹🇹","🇹🇳","🇹🇷","🇹🇲","🇹🇻","🇺🇬",
    "🇺🇦","🇦🇪","🇬🇧","🇺🇸","🇺🇾","🇺🇿","🇻🇺","🇻🇪","🇻🇳","🇾🇪",
    "🇿🇲","🇿🇼","🏳️","🏴","🚩","🏁",
]

FIRE_WATER_EMOJIS = [
    "🔥","💧","🌊","💦","🫧","❄️","🌬️","🌸","🌺","🌻",
    "🌹","🏵️","🐠","🐟","🐋","🦈","🪸","🌊","🔥","💧",
    "🌊","💦","🔥","🌊","💧","🫧","❄️","🌬️","🔥","💧",
]

MOON_EMOJIS = ["🌑","🌒","🌓","🌔","🌕","🌖","🌗","🌘"]

HEART_EMOJIS = [
    "❤️","🧡","💛","💚","🩵","💙","💜","🖤","🩶","🤍",
    "💘","💝","💗","💞","💓","💕","🩷","💌",
]

# ============================================================
# TEXTS (CONVERTED TO SANS)
# ============================================================
_SPAM_BASE = [
   "˖𖦹<target> ʙʜᴀɴɢɪ ᴋᴇ ʟᴀᴅᴋᴇ ᴀᴜᴋᴀᴛ ʙᴀɴᴀ ғʏᴛᴇʀ ʙᴀɴ ɴᴇ ᴋɪ {🤢} 𖦹⊹ ࣪ ˖𓆝 𓆟 𓆞⊹ ࣪ ˖𖦹\n"*10,
    "𝐀ɴ𝐓ᴀ𝐑 𝐌ᴀ𝐍ᴛ𝐀ʀ 𝐒ʜ𝐀ᴛ𝐀ɴ𝐈 𝐊ʜ𝐎ᴘ𝐃ᴀ انتر منتر شیطانی کھوپڑا <target> 𝐓ᴇ𝐑ɪ 𝐌ᴀ𝐀 𝐊ᴀ 𝐁ʜ𝐎s𝐃ᴀ  -/- ❤️‍🩹\n"*10,
    "𝐀ɴ𝐓ᴀ𝐑 𝐌ᴀ𝐍ᴛ𝐀ʀ 𝐒ʜ𝐀ᴛ𝐀ɴ𝐈 𝐊ʜ𝐎ᴘ𝐃ᴀ انتر منتر شیطانی کھوپڑا <target> 𝐓ᴇ𝐑ɪ 𝐌ᴀ𝐀 𝐊ᴀ 𝐁ʜ𝐎s𝐃ᴀ  -/- 🤍\n"*10,
    "<target> sꪶꪖꪜꫀ ִֶָ. ..𓂃 ࣪ ִֶָ🌈་༘࿐  𝗟𝗡𝗗 𝗖𝗛𝗢𝗢𝗦 -/- 🥵\n"*10,
    "<target> ᴛᴇʀɪ ᴍᴀᴀ ᴋᴏ ɪᴛɴᴀ ᴄʜᴏᴅᴜɴɢᴀ ᴋɪ ɴᴇxᴛ ᴛɪᴍᴇ ᴄʜᴜᴅɴᴇ ʟᴀʏᴀᴋ ɴʜɪ ʀᴀʜᴇɢɪ  {😂] ﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌﹌\n"*10,﹌﹌\n")*10,
]
SPAM_TEXTS = _SPAM_BASE * 10  # 50 total

SLIDE_TEXTS = [
    "Cp cp mein maja ny bolke app अपनी मां कितने अच्छे से चूदwate हो😎🔥😎🔥😎",
    "तेरी मां को इतना चोदा है मैने \nअपनी मां से पूछ आज भी याद करती होगी मुझे 🙈🔥🙈🔥🙈🔥🙈🔥🙈",
    "चल GK का question है तेरी मां कब कब chudi ? 🥵🔥\n\nOption\n1. पूरे दिन\n2. Opt 1\n3. Opt 2\n4. उपर्युक्त सभी",
    "तेरी मां को canteen में lejaa के चोदूं सबके सामने तो अच्छा लगेगा ?? 😎🔥",
    "𝐖ᴏ 𝐁𝐇ɪ 𝐊ʏᴀ 𝐆ᴏʟ𝐃ᴇɴ 𝐃ɪɴ 𝐓𝐇ᴇ 𝐉ᴀʙ 𝐓ᴇʀɪ 𝐌ᴀᴀ 𝐌ᴇʀ𝐞 𝐒ᴀᴛʜ 𝐒ᴏʏᴀ 𝐊ʀᴛɪ 𝐓𝐡𝐢 𝐎ʟⴷ 𝐌ᴇᴍᴏʀɪᴇs 😖💔"
]

# ============================================================
# SHARED STATE & FLOOD CONTROL MITIGATION (DEFAULT DELAY 0.2)
# ============================================================
group_settings = {}   
sudo_users = set()
global_flags = {}     
flags_lock = threading.Lock()

_tl = threading.local()

def _local_tasks():
    if not hasattr(_tl, "tasks"):
        _tl.tasks = {}
    return _tl.tasks

def get_prefix(chat_id):
    return "!"

def get_speed(chat_id, default):
    return group_settings.get(chat_id, {}).get("speed") or default

def is_owner(uid):
    return uid == OWNER_ID

def is_auth(uid):
    return uid == OWNER_ID or uid in sudo_users

def flag_key(chat_id, name):
    return (chat_id, name)

def set_flag(chat_id, name, data=True):
    with flags_lock:
        global_flags[flag_key(chat_id, name)] = data

def clear_flag(chat_id, name):
    with flags_lock:
        return global_flags.pop(flag_key(chat_id, name), None)

def flag_active(chat_id, name):
    return flag_key(chat_id, name) in global_flags

def all_flags_for_chat(chat_id):
    return [k[1] for k in global_flags if k[0] == chat_id]

# --- ANTIFLOOD SLEEP HELPER WITH JITTER ---
async def _safe_sleep_with_jitter(base_delay):
    jitter = random.uniform(0.01, 0.03)
    await asyncio.sleep(max(0.05, base_delay + jitter))

# ============================================================
# MESSAGE HANDLER
# ============================================================
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text:
        return

    uid  = update.effective_user.id
    cid  = update.effective_chat.id
    text = update.message.text.strip()
    pfx  = get_prefix(cid)

    if not is_auth(uid):
        return

    if text.startswith(pfx + "delay"):
        await cmd_delay(update, cid, text, pfx)

    elif text.startswith(pfx + "sudo") and is_owner(uid):
        await cmd_sudo(update, text, pfx)
    elif text.startswith(pfx + "delsudo") and is_owner(uid):
        await cmd_delsudo(update, text, pfx)
    elif text.lower().startswith(pfx + "listsudo"):
        await cmd_listsudo(update)

    elif text.lower() in (pfx + "latency", pfx + "ping"):
        await cmd_latency(update)
    elif text.lower() == pfx + "work":
        await cmd_work(update, cid, pfx)
    elif text.lower() == pfx + "menu":
        await cmd_menu(update, pfx)
    elif text.lower() == pfx + "admins" and is_owner(uid):
        await cmd_admins(update, context, cid)

    elif text.startswith(pfx + "fnc"):
        base = text[len(pfx + "fnc"):].strip()
        await start_nc(update, context, cid, "fnc", base, pfx,
                       COUNTRY_EMOJIS, lambda e, b: f"{e} {b} {e}", default_spd=0.2)

    elif text.startswith(pfx + "goranc"):
        base = text[len(pfx + "goranc"):].strip()
        await start_nc(update, context, cid, "goranc", base, pfx,
                       FIRE_WATER_EMOJIS, lambda e, b: f"{e} {b} {e}", default_spd=0.2)

    elif text.startswith(pfx + "ncmoon"):
        base = text[len(pfx + "ncmoon"):].strip()
        await start_nc(update, context, cid, "ncmoon", base, pfx,
                       MOON_EMOJIS, lambda e, b: f"{e} {b} {e}", default_spd=0.2)

    elif text.startswith(pfx + "alrnc"):
        base = text[len(pfx + "alrnc"):].strip()
        await start_nc(update, context, cid, "alrnc", base, pfx,
                       HEART_EMOJIS, lambda e, b: f"{b} ᴛᴇʀɪ ʙʜᴇɴ ʀᴀɴᴅ ({e})", default_spd=0.2)

    elif text.startswith(pfx + "lovenc"):
        base = text[len(pfx + "lovenc"):].strip()
        await start_nc(update, context, cid, "lovenc", base, pfx,
                       HEART_EMOJIS, lambda e, b: f"{b} {e}", default_spd=0.2)

    elif text.startswith(pfx + "gorakeng"):
        base = text[len(pfx + "gorakeng"):].strip()
        await cmd_gorakeng(update, context, cid, base, pfx)

    elif text.startswith(pfx + "raid"):
        base = text[len(pfx + "raid"):].strip()
        await cmd_raid(update, context, cid, base, pfx)

    elif text.startswith(pfx + "slay"):
        await cmd_slay(update, context, cid, pfx)

    elif text.startswith(pfx + "d"):
        name = text[len(pfx + "d"):].strip()
        await cmd_stop(update, cid, name, pfx)


# ============================================================
# COMMAND IMPLEMENTATIONS
# ============================================================

async def cmd_delay(update, cid, text, pfx):
    val = text[len(pfx + "delay"):].strip()
    try:
        speed = float(val)
        if cid not in group_settings:
            group_settings[cid] = {}
        group_settings[cid]["speed"] = speed
        await update.message.reply_text(to_sans(f"⚡ Pacing interval adjusted to {speed}s"))
    except ValueError:
        await update.message.reply_text(to_sans(f"Usage: {pfx}delay 0.2"))


async def cmd_sudo(update, text, pfx):
    uid = _resolve_user(update, text, pfx + "sudo")
    if uid is None:
        await update.message.reply_text(to_sans(f"Usage: {pfx}sudo <user_id> or reply to a message"))
        return
    sudo_users.add(uid)
    await update.message.reply_text(to_sans(f"🔐 Security clearance granted to ID: {uid}"))


async def cmd_delsudo(update, text, pfx):
    uid = _resolve_user(update, text, pfx + "delsudo")
    if uid is None:
        await update.message.reply_text(to_sans(f"Usage: {pfx}delsudo <user_id> or reply to a message"))
        return
    sudo_users.discard(uid)
    await update.message.reply_text(to_sans(f"🔒 Security clearance revoked for ID: {uid}"))


def _resolve_user(update, text, cmd):
    if update.message.reply_to_message:
        return update.message.reply_to_message.from_user.id
    rest = text[len(cmd):].strip()
    try:
        return int(rest)
    except (ValueError, TypeError):
        return None


async def cmd_listsudo(update):
    lines = [
        to_sans("🛡️ Core Controller"),
        f"   └ {OWNER_ID}",
        "",
        to_sans("🔑 Authorized Operators"),
    ]
    if sudo_users:
        for u in sudo_users:
            lines.append(f"   └ {u}")
    else:
        lines.append(to_sans("   └ None"))
    await update.message.reply_text("\n".join(lines))


async def cmd_latency(update):
    t = time.monotonic()
    msg = await update.message.reply_text(to_sans("📡 Analyzing connection..."))
    ms = round((time.monotonic() - t) * 1000)
    await msg.edit_text(to_sans(f"📡 Response Latency: {ms}ms"))


async def cmd_work(update, cid, pfx):
    loops = all_flags_for_chat(cid)
    if not loops:
        await update.message.reply_text(to_sans("📭 Zero active routines found in this environment."))
        return
    lines = [to_sans("⚡ Running Background Routines:")]
    for name in loops:
        lines.append(f"  • {to_sans(name)}  →  {pfx}d{name}")
    await update.message.reply_text("\n".join(lines))


async def cmd_menu(update, pfx):
    menu_raw = (
        "┏━━━━━━━━━━━━━━━━━━━━━┓\n"
        "┃    ❖ 𝗚𝗢𝗥𝗔 𝗖𝗢𝗥𝗘 𝗩4.8 ❖    ┃\n"
        "┗━━━━━━━━━━━━━━━━━━━━━┛\n\n"
        "✦ [ CORE ROTATION MODULES ]\n"
        f"  • {pfx}fnc <text>\n"
        f"  • {pfx}goranc <text>\n"
        f"  • {pfx}ncmoon <text>\n"
        f"  • {pfx}alrnc <text>\n"
        f"  • {pfx}lovenc <text>\n\n"
        "✦ [ MODULE TERMINATORS ]\n"
        f"  • {pfx}dfnc\n"
        f"  • {pfx}dgoranc\n"
        f"  • {pfx}dncmoon\n"
        f"  • {pfx}dalrnc\n"
        f"  • {pfx}dlovenc\n\n"
        "✦ [ EXECUTION & STRIKE TOOLS ]\n"
        f"  • {pfx}raid <target>\n"
        f"  • {pfx}slay [reply to target]\n"
        f"  • {pfx}gorakeng <text>\n\n"
        "✦ [ STRIKE TERMINATORS ]\n"
        f"  • {pfx}draid\n"
        f"  • {pfx}dslay\n"
        f"  • {pfx}dgorakeng\n\n"
        "✦ [ SYSTEM CONFIGURATION ]\n"
        f"  • {pfx}ping\n"
        f"  • {pfx}delay <seconds>\n"
        f"  • {pfx}work\n"
        f"  • {pfx}sudo / {pfx}delsudo\n"
        f"  • {pfx}listsudo\n"
        f"  • {pfx}admins\n\n"
        f"⚙️ Trigger Symbol : [{pfx}]\n"
        "🔐 Status : Secure & Operational"
    )
    await update.message.reply_text(to_sans(menu_raw))


async def cmd_admins(update, context, cid):
    results = []
    for token in BOT_TOKENS:
        token = token.strip()
        if not token or token.startswith("TOKEN"):
            continue
        bot_id = int(token.split(":")[0])
        try:
            await context.bot.promote_chat_member(
                chat_id=cid,
                user_id=bot_id,
                can_change_info=True,
                can_delete_messages=True,
                can_invite_users=True,
                can_restrict_members=True,
                can_pin_messages=True,
                can_manage_chat=True,
            )
            results.append(to_sans(f"✅ Node {bot_id} → Elevated"))
        except Exception:
            results.append(to_sans(f"❌ Node {bot_id} → Restricted"))
    await update.message.reply_text("\n".join(results))


# ============================================================
# NC LOOP
# ============================================================

async def start_nc(update, context, cid, name, base, pfx,
                   emojis, fmt_fn, default_spd=0.2):
    if not base:
        await update.message.reply_text(to_sans(f"Usage: {pfx}{name} <BASE_TEXT>"))
        return

    tasks = _local_tasks()
    key   = flag_key(cid, name)

    if flag_active(cid, name):
        task = tasks.get(key)
        if task and not task.done():
            await update.message.reply_text(
                to_sans(f"Routine already active. Use {pfx}d{name} to halt."))
            return

    set_flag(cid, name, base)
    await update.message.reply_text(to_sans(f"⚡ Module [{name}] initialized successfully."))

    task = asyncio.create_task(
        _nc_loop(context, cid, name, base, emojis, fmt_fn, default_spd))
    tasks[key] = task


async def _nc_loop(context, cid, name, base, emojis, fmt_fn, default_spd,
                   flag_name=None):
    watch = flag_name or name
    idx   = 0
    try:
        while flag_active(cid, watch):
            emoji = emojis[idx % len(emojis)]
            title = fmt_fn(emoji, base)
            try:
                await context.bot.set_chat_title(cid, title)
            except Exception as e:
                err_str = str(e).lower()
                if "flood" in err_str or "retry after" in err_str:
                    logger.warning(f"[Rate-Limit Mitigation] Threshold hit. Pausing execution.")
                    await asyncio.sleep(4.0)
                else:
                    logger.debug(f"[{name}] title execution error: {e}")
                    await asyncio.sleep(1.5)
                continue
            idx += 1
            target_delay = get_speed(cid, default_spd)
            await _safe_sleep_with_jitter(target_delay)
    except asyncio.CancelledError:
        pass
    finally:
        _local_tasks().pop(flag_key(cid, name), None)


# ============================================================
# SPAM (RAID)
# ============================================================

async def cmd_raid(update, context, cid, base, pfx):
    if not base:
        await update.message.reply_text(to_sans(f"Usage: {pfx}raid <BASE_TEXT>"))
        return

    tasks = _local_tasks()
    key   = flag_key(cid, "raid")

    if flag_active(cid, "raid"):
        task = tasks.get(key)
        if task and not task.done():
            await update.message.reply_text(
                to_sans(f"Strike routine already active. Use {pfx}draid to halt."))
            return

    set_flag(cid, "raid", base)
    await update.message.reply_text(to_sans(f"⚔️ Strike module deployed against target: {base}"))

    task = asyncio.create_task(_raid_loop(context, cid, base))
    tasks[key] = task


async def _raid_loop(context, cid, base, flag_name="raid"):
    try:
        while flag_active(cid, flag_name):
            tmpl = random.choice(SPAM_TEXTS)
            msg  = tmpl.replace("<target>", base)
            try:
                await context.bot.send_message(cid, msg)
            except Exception as e:
                err_str = str(e).lower()
                if "flood" in err_str or "retry after" in err_str:
                    logger.warning(f"[Rate-Limit Mitigation] Flood limit intercepted. Backing off.")
                    await asyncio.sleep(4.0)
                else:
                    logger.debug(f"[strike error] {e}")
                    await asyncio.sleep(1.5)
                continue
            
            target_delay = get_speed(cid, 0.2)
            await _safe_sleep_with_jitter(target_delay)
    except asyncio.CancelledError:
        pass
    finally:
        _local_tasks().pop(flag_key(cid, flag_name), None)


# ============================================================
# GORAKENG
# ============================================================

async def cmd_gorakeng(update, context, cid, base, pfx):
    if not base:
        await update.message.reply_text(to_sans(f"Usage: {pfx}gorakeng <TEXT>"))
        return

    tasks = _local_tasks()

    if flag_active(cid, "gorakeng"):
        await update.message.reply_text(to_sans(f"Overdrive protocol already engaged! Use {pfx}dgorakeng to halt."))
        return

    set_flag(cid, "gorakeng", base)
    await update.message.reply_text(
        to_sans(f"💥 OVERDRIVE PROTOCOL ENGAGED\n"
                f"• Multi-threaded anti-flood pacing active\n"
                f"• Termination command: {pfx}dgorakeng"))

    t_nc = asyncio.create_task(
        _nc_loop(
            context, cid,
            name="rgm_nc",
            base=base,
            emojis=HEART_EMOJIS,
            fmt_fn=lambda e, b: f"{b} ᴛᴇʀɪ ʙʜᴇɴ ʀᴀɴᴅ ({e})",
            default_spd=0.2,
            flag_name="gorakeng",
        )
    )

    t_raid = asyncio.create_task(
        _raid_loop(context, cid, base, flag_name="gorakeng")
    )

    tasks[flag_key(cid, "rgm_nc")]   = t_nc
    tasks[flag_key(cid, "rgm_raid")] = t_raid


# ============================================================
# SLIDE
# ============================================================

async def cmd_slay(update, context, cid, pfx):
    if not update.message.reply_to_message:
        await update.message.reply_text(to_sans("Target context missing. Reply to a message to execute."))
        return

    target_msg_id = update.message.reply_to_message.message_id
    tasks = _local_tasks()
    key   = flag_key(cid, "slay")

    if flag_active(cid, "slay"):
        await update.message.reply_text(to_sans(f"Execution sequence already active. Use {pfx}dslay to halt."))
        return

    set_flag(cid, "slay", target_msg_id)
    await update.message.reply_text(to_sans("🗡️ Targeted execution sequence initiated."))

    task = asyncio.create_task(_slay_loop(context, cid, target_msg_id))
    tasks[key] = task


async def _slay_loop(context, cid, target_msg_id):
    try:
        while flag_active(cid, "slay"):
            text = random.choice(SLIDE_TEXTS)
            try:
                await context.bot.send_message(
                    cid, text, reply_to_message_id=target_msg_id)
            except Exception as e:
                err_str = str(e).lower()
                if "flood" in err_str or "retry after" in err_str:
                    await asyncio.sleep(4.0)
                else:
                    await asyncio.sleep(1.5)
                continue
            
            target_delay = get_speed(cid, 0.2)
            await _safe_sleep_with_jitter(target_delay)
    except asyncio.CancelledError:
        pass
    finally:
        _local_tasks().pop(flag_key(cid, "slay"), None)


# ============================================================
# STOP HANDLER
# ============================================================

async def cmd_stop(update, cid, name, pfx):
    if not name:
        await update.message.reply_text(to_sans(f"Usage: {pfx}d<routine_name> e.g. {pfx}draid"))
        return

    removed = clear_flag(cid, name)

    tasks = _local_tasks()
    task = tasks.pop(flag_key(cid, name), None)
    if task and not task.done():
        task.cancel()

    if name == "gorakeng":
        for sub in ("rgm_nc", "rgm_raid"):
            st = tasks.pop(flag_key(cid, sub), None)
            if st and not st.done():
                st.cancel()

    if removed is not None:
        await update.message.reply_text(to_sans(f"✅ Routine successfully terminated: {name}"))
    else:
        await update.message.reply_text(to_sans(f"❌ No active routine found: {name}\nUse {pfx}work to audit running tasks."))


# ============================================================
# MULTI-TOKEN RUNNER
# ============================================================

def _run_bot(token, bot_num):
    async def _start():
        app = Application.builder().token(token).build()
        app.add_handler(MessageHandler(filters.TEXT, handle_message))
        await app.initialize()
        await app.start()
        await app.updater.start_polling()
        print(f"✅ Node instance {bot_num} operational and synchronized.")
        try:
            while True:
                await asyncio.sleep(3600)
        except (asyncio.CancelledError, KeyboardInterrupt):
            pass
        finally:
            try: await app.updater.stop()
            except Exception: pass
            try: await app.stop()
            except Exception: pass
            try: await app.shutdown()
            except Exception: pass

    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    try:
        loop.run_until_complete(_start())
    except Exception as e:
        print(f"❌ Node {bot_num} error encountered: {e}")
    finally:
        loop.close()


def main():
    print("=" * 50)
    print("         ❖ SECURE MULTI-NODE DAEMON v4.8 ❖")
    print(f"      Operator ID : {OWNER_ID}")
    print("=" * 50)

    tokens = [t for t in BOT_TOKENS
              if t.strip() and not t.strip().startswith("TOKEN")]
    print(f"   Active Nodes Initialized : {len(tokens)}")
    print("=" * 50)

    if not tokens:
        print("No valid connection tokens detected.")
        return

    threads = []
    for i, token in enumerate(tokens, 1):
        t = threading.Thread(
            target=_run_bot, args=(token, i),
            daemon=True, name=f"NodeThread-{i}")
        t.start()
        threads.append(t)
        time.sleep(0.4)

    print("All distributed nodes deployed. Press Ctrl+C to shutdown.\n")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("Terminating cluster nodes safely...")


if __name__ == "__main__":
    main()
