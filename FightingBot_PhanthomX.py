import os
import re
from telegram import Update
from telegram.ext import (
    Application,
    MessageHandler,
    CommandHandler,
    BusinessConnectionHandler,
    ContextTypes,
    filters
)

# Token Render ke Environment Variables ya yahan apne PC par set karo.
BOT_TOKEN = os.getenv("BOT_TOKEN", "")
print("Token exists:", bool(BOT_TOKEN))

# Apne 4 messages yahan set karo (same as before)
REPLIES = [
    "तेरी माँ की चूत में डालूँ बम का तड़का, उस रंडी की चीखें सुन के हिल जाए पूरा संसार 💦",

"तेरी बहन की फूदी को फाड़ूँ इस क़लम से, उस कुतिया के चूची पे लिखूँ गालियाँ हर क़दम से 💦",

"तेरी माँ रंडी, चोदूँ रात दिन बिना थकान, उसकी चूत से पानी निकालूँ जैसे टूट जाए बंधन 💦",

"तेरी बहन की गाँड में घुसाऊँ लोहे का डंडा, उस फाहिश की चीख पे नाचूँ मैं झंडा 💦",

"तेरी माँ की चूत की शायरी सुन ले ऐ साले, उस रंडी को चोद चोद के बना दूँगा मैं लाले 💦",

"तेरी बहन को बिठा के चोदूँ चार चार लोगों से, उस कुतिया की चूत से खून निकालूँ इस ज़ोर से 💦",

"तेरी माँ की फूदी पे थूक के लिखूँ अपना नाम, उस रंडी की चूची दबाऊँ हर सुबह शाम 💦",

"तेरी बहन की चूत का पानी पीऊँ मैं जाम भर के, उस फाहिश को पेलूँ इतना कि चिल्लाए घर घर के 💦",

"तेरी माँ बहन दोनों को बनाऊँ अपनी रखैल, उनकी गाँड चूत दोनों फाड़ूँ बिना किसी के खौफ के 💦",

"तेरी माँ की चूत, तेरी बहन की गाँड, दोनों रंडियों को चोद के बनाऊँ मैं अपना ब्रांड 💦",

"तेरी माँ की चूत में घुसाऊँ पूरा हाथी का सूँड़, उस रंडी की चीखें गूँजें पूरे गाँव की भीड़ 💦",

"तेरी बहन की गाँड फाड़ूँ इतनी कि फट जाए कमर, उस कुतिया के मुँह से निकले खून भरा लार 💦",

"तेरी माँ को पलंग पे बाँध के चोदूँ सुबह से रात, उसकी चूत से पानी बहे जैसे टूटे बाँध की बात 💦",

"तेरी बहन की चूची काट के रख दूँ जेब में ताश, उस फाहिश की चीख सुन के काँपे पूरा आसपास 💦",

"तेरी माँ की फूदी में भरूँ गर्म कोयला का ढेर, उस रंडी के रोने से थर्राए पूरा शहर 💦",

"तेरी बहन को घुटनों पे बिठा के चोदूँ दोनों छेद, उसकी चीखें इतनी तेज़ कि फट जाएँ कान के भेद 💦",

"तेरी माँ की चूत चाटूँ कुत्ते की तरह रात भर, उस रंडी को पेलूँ इतना कि भूल जाए अपना घर 💦",

"तेरी बहन की गाँड में ठोकूँ लोहे की कील, उस कुतिया की चीख पे नाचूँ मैं हर महफ़िल 💦",

"तेरी माँ बहन को एक साथ चोदूँ बिना रुके साँस, दोनों रंडियों की चीखें बन जाएँ मेरी प्यास 💦",

"तेरी माँ की चूत, तेरी बहन का मुँह, तीनों छेद फाड़ दूँ जब तक न निकले उनकी रूह 💦"


]

# New user ke liye welcome message - apne hisaab se edit kar lena.
WELCOME_MESSAGE = "👋 Welcome! Thanks for connecting with Fighting Bot. ⚔️"

# 5 demo keywords - apne hisaab se edit kar lena.
# Keyword message mein kahin bhi milega to uska reply aayega.
KEYWORD_REPLIES = {
    "goddex": "tera baap goddex maa ke lode ! 👋",
    "diva": "yaad mat dila yaar aapki bhabhi thi ! 😊",
    "good morning": "Good morning! ☀️",
    "thanks": "You're welcome! ❤️",
    "bye": "Goodbye! Take care. 👋"
}

# Normal bot chats: har user ka alag status, counter aur sent-message list.
user_enabled = set()
user_counter = {}
user_sent_messages = {}
welcomed_users = set()

# Telegram Business: har connected account + chat ka alag status/counter.
business_owner_ids = {}
business_enabled_chats = set()
business_user_counter = {}
business_sent_messages = {}
business_welcomed_chats = set()


def get_keyword_reply(text):
    text = (text or "").lower()
    for keyword, reply in KEYWORD_REPLIES.items():
        if re.search(r"\b" + re.escape(keyword) + r"\b", text):
            return reply
    return None


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    user_enabled.add(user_id)

    # Naye user ko welcome message sirf pehli baar bhejo.
    if user_id not in welcomed_users:
        welcome = await update.effective_message.reply_text(WELCOME_MESSAGE)
        user_sent_messages.setdefault(user_id, []).append(welcome.message_id)
        welcomed_users.add(user_id)

    started = await update.effective_message.reply_text(
        "✅ Auto-reply started! Ab messages par replies milenge."
    )
    user_sent_messages.setdefault(user_id, []).append(started.message_id)


async def stop(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    user_enabled.discard(user_id)
    stopped = await update.effective_message.reply_text(
        "⛔ Auto-reply stopped. Dobara chalu karne ke liye /start bhejo."
    )
    user_sent_messages.setdefault(user_id, []).append(stopped.message_id)


async def erase(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    message_ids = user_sent_messages.pop(user_id, [])

    deleted = 0
    for message_id in message_ids:
        try:
            await context.bot.delete_message(
                chat_id=update.effective_chat.id,
                message_id=message_id
            )
            deleted += 1
        except Exception:
            pass

    # Counter reset; automation ON/OFF status same rahega.
    user_counter[user_id] = 0
    # Confirmation nahi bhejte, taaki chat clean rahe.


async def user_details(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    chat = update.effective_chat
    username = f"@{user.username}" if user and user.username else "Not set"
    first_name = user.first_name if user else "Unknown"
    last_name = user.last_name if user and user.last_name else "Not set"

    details = (
        "👤 USER DETAILS\n\n"
        f"Name: {first_name} {last_name}\n"
        f"Username: {username}\n"
        f"User ID: {user.id if user else 'Unknown'}\n"
        f"Chat ID: {chat.id if chat else 'Unknown'}\n"
        f"Chat Type: {chat.type if chat else 'Unknown'}"
    )
    await update.effective_message.reply_text(details)


async def auto_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.effective_user:
        return

    user_id = update.effective_user.id

    # Naye user ka pehla message kuch bhi ho, welcome ek baar bhejo.
    if user_id not in welcomed_users:
        welcome = await update.message.reply_text(WELCOME_MESSAGE)
        user_sent_messages.setdefault(user_id, []).append(welcome.message_id)
        welcomed_users.add(user_id)

    # 4 rotating messages / keyword replies sirf /start ke baad chalenge.
    if user_id not in user_enabled:
        return

    text = update.message.text or ""
    reply = get_keyword_reply(text)

    if reply is None:
        count = user_counter.get(user_id, 0)
        reply = REPLIES[count % len(REPLIES)]
        user_counter[user_id] = count + 1

    sent = await update.message.reply_text(reply)
    user_sent_messages.setdefault(user_id, []).append(sent.message_id)


async def business_connection(update: Update, context: ContextTypes.DEFAULT_TYPE):
    connection = update.business_connection
    if connection.is_enabled:
        business_owner_ids[connection.id] = connection.user.id
    else:
        business_owner_ids.pop(connection.id, None)
        # Is connection ke enabled chats aur counters remove karo.
        for key in list(business_enabled_chats):
            if key[0] == connection.id:
                business_enabled_chats.discard(key)


async def business_auto_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.business_message
    if message is None or message.business_connection_id is None:
        return

    connection_id = message.business_connection_id
    owner_id = business_owner_ids.get(connection_id)

    if owner_id is None:
        try:
            connection = await context.bot.get_business_connection(connection_id)
        except Exception:
            return
        if not connection.is_enabled:
            return
        owner_id = connection.user.id
        business_owner_ids[connection_id] = owner_id

    chat_key = (connection_id, message.chat_id)
    text = (message.text or "").strip()

    # Naye external user ka pehla message kuch bhi ho, welcome ek baar bhejo.
    is_owner_message = bool(message.from_user and message.from_user.id == owner_id)
    if not is_owner_message and chat_key not in business_welcomed_chats:
        welcome = await context.bot.send_message(
            chat_id=message.chat_id,
            text=WELCOME_MESSAGE,
            business_connection_id=connection_id
        )
        business_sent_messages.setdefault(chat_key, []).append(welcome.message_id)
        business_welcomed_chats.add(chat_key)

    # Commands account owner ke liye hain; saamne wala user inhe trigger nahi karega.
    if is_owner_message:
        command = text.split()[0].split("@")[0].lower() if text else ""

        if command == "/start":
            business_enabled_chats.add(chat_key)

            started = await context.bot.send_message(
                chat_id=message.chat_id,
                text="✅ Auto-reply started!",
                business_connection_id=connection_id
            )
            business_sent_messages.setdefault(chat_key, []).append(started.message_id)
        elif command == "/stop":
            business_enabled_chats.discard(chat_key)
            stopped = await context.bot.send_message(
                chat_id=message.chat_id,
                text="⛔ Auto-reply stopped. Dobara chalu karne ke liye /start bhejo.",
                business_connection_id=connection_id
            )
            business_sent_messages.setdefault(chat_key, []).append(stopped.message_id)
        elif command == "/erase":
            ids = business_sent_messages.pop(chat_key, [])
            deleted = 0
            for message_id in ids:
                try:
                    await context.bot.delete_message(
                        chat_id=message.chat_id,
                        message_id=message_id,
                        business_connection_id=connection_id
                    )
                    deleted += 1
                except Exception:
                    pass
            business_user_counter[chat_key] = 0
            # Confirmation nahi bhejte, taaki chat clean rahe.
        elif command == "/user":
            username = (
                f"@{message.chat.username}"
                if getattr(message.chat, "username", None)
                else "Not set"
            )
            await context.bot.send_message(
                chat_id=message.chat_id,
                text=(
                    "👤 CHAT USER DETAILS\n\n"
                    f"Name: {message.chat.first_name or 'Unknown'}\n"
                    f"Username: {username}\n"
                    f"Chat ID: {message.chat_id}\n"
                    f"Chat Type: {message.chat.type}"
                ),
                business_connection_id=connection_id
            )
        return

    # Bot ke apne business messages ko ignore karo.
    if getattr(message, "sender_business_bot", None):
        return

    # Default OFF: owner ko us chat mein /start bhejna hoga.
    if chat_key not in business_enabled_chats:
        return

    reply = get_keyword_reply(text)
    if reply is None:
        count = business_user_counter.get(chat_key, 0)
        reply = REPLIES[count % len(REPLIES)]
        business_user_counter[chat_key] = count + 1

    sent = await context.bot.send_message(
        chat_id=message.chat_id,
        text=reply,
        business_connection_id=connection_id
    )
    business_sent_messages.setdefault(chat_key, []).append(sent.message_id)


def main():
    if not BOT_TOKEN:
        raise RuntimeError(
            "BOT_TOKEN missing hai. Render Environment Variables mein BOT_TOKEN set karo."
        )

    app = Application.builder().token(BOT_TOKEN).build()

    # Normal Telegram bot commands.
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("stop", stop))
    app.add_handler(CommandHandler("erase", erase))
    app.add_handler(CommandHandler("user", user_details))

    app.add_handler(
        MessageHandler(
            filters.UpdateType.MESSAGE & filters.TEXT & ~filters.COMMAND,
            auto_reply
        )
    )

    # Telegram Business support: har connected account/chat independently.
    app.add_handler(BusinessConnectionHandler(business_connection))
    app.add_handler(
        MessageHandler(
            filters.UpdateType.BUSINESS_MESSAGE & filters.TEXT,
            business_auto_reply
        )
    )

    print("Fighting Bot is running...")
    app.run_polling(
        allowed_updates=["message", "business_connection", "business_message"]
    )


if __name__ == "__main__":
    main()
