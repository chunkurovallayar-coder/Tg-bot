import os
import json
import asyncio
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, MessageHandler, filters

DB_FILE = "users_db.json"

def load_users():
    if os.path.exists(DB_FILE):
        try:
            with open(DB_FILE, "r") as f:
                return set(json.load(f))
        except:
            return set()
    return set()

def save_users(users):
    with open(DB_FILE, "w") as f:
        json.dump(list(users), f)

seen_users = load_users()

async def handle_business_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.business_message
    if not message or not message.from_user:
        return

    user_id = message.from_user.id
    
    # Проверка: если уже писали, игнорим
    if user_id in seen_users:
        return
    
    # Запоминаем
    seen_users.add(user_id)
    save_users(seen_users)
    
    await asyncio.sleep(2) # Пауза, чтобы было похоже на человека
    
    text = (
        "Привет, могу подарить тебе 💎/🏆/💍 на твой выбор за 1 простое задание "
        "(прости что не просто так)\n\n"
        "В тик токе вбей в поиск *тг подарки* или *тг звезды* и напиши по 1 коментарию в 10 любых видео\n\n"
        "Писать это:     Кому? @avianest \n\n"
        "Каждый свой комментарий лайкай и скринь\n\n"
        "Скинешь мне 10 скриншотов (10 комментариев)"
    )
    
    try:
        await context.bot.send_message(
            chat_id=message.chat_id,
            text=text,
            parse_mode="Markdown",
            business_connection_id=message.business_connection_id
        )
    except Exception as e:
        print(f"Ошибка: {e}")

def main():
    TOKEN = os.environ.get("BOT_TOKEN")
    if not TOKEN:
        print("ОШИБКА: Нет токена!")
        return
        
    app = ApplicationBuilder().token(TOKEN).build()
    # Ловим вообще любые сообщения (стикеры, текст, фото)
    app.add_handler(MessageHandler(filters.UpdateType.BUSINESS_MESSAGE, handle_business_message))
    
    print("Бот-секретарь запущен...")
    app.run_polling()

if __name__ == "__main__":
    main()
