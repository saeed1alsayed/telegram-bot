import os
import telebot

BOT_TOKEN = os.environ.get("BOT_TOKEN")
ADMIN_IDS = [222222] # حط الايدي تبعك من @userinfobot
MASTER_PASSWORD = "As23005000"

bot = telebot.TeleBot(BOT_TOKEN)

waiting_for_password = {}
current_words = {"internal": "غير محدد", "external": "غير محدد"}

@bot.message_handler(commands=["start"])
def handle_start(message):
    user_id = message.from_user.id
    waiting_for_password[user_id] = True
    bot.send_message(message.chat.id, "🔒 هذا البوت مقفل.\nالرجاء إدخال كلمة السر للمتابعة:")

@bot.message_handler(commands=["setwords"])
def handle_setwords(message):
    if message.from_user.id not in ADMIN_IDS:
        bot.send_message(message.chat.id, "⛔ هذا الأمر مخصص للأدمن فقط.")
        return
    parts = message.text.split(maxsplit=1)
    if len(parts) < 2 or len(parts[1].split())!= 2:
        bot.send_message(message.chat.id, "الاستخدام:\n/setwords الكلمة_الداخلية الكلمة_الخارجية")
        return
    internal, external = parts[1].split()
    current_words["internal"] = internal
    current_words["external"] = external
    bot.send_message(message.chat.id, f"✅ تم التحديث:\nالداخلية: {internal}\nالخارجية: {external}")

@bot.message_handler(func=lambda m: True)
def handle_text(message):
    user_id = message.from_user.id
    if not waiting_for_password.get(user_id, False):
        bot.send_message(message.chat.id, "الرجاء الضغط على /start أولاً.")
        return
    entered_password = message.text.strip()
    try:
        bot.delete_message(message.chat.id, message.message_id)
    except Exception:
        pass
    if entered_password == MASTER_PASSWORD:
        waiting_for_password[user_id] = False
        reply = f"✅ كلمة السر صحيحة.\n\n📌 الداخلية: {current_words['internal']}\n📌 الخارجية: {current_words['external']}"
        bot.send_message(message.chat.id, reply)
    else:
        bot.send_message(message.chat.id, "❌ كلمة السر خاطئة. حاول مرة أخرى أو اضغط /start.")

if __name__ == "__main__":
    print("Bot is running...")
    bot.infinity_polling()