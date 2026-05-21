import os
import django
import telebot

from dotenv import load_dotenv
from telebot import types
from deep_translator import GoogleTranslator

# ---------------- ENV ----------------

load_dotenv()

os.environ.setdefault(
    'DJANGO_SETTINGS_MODULE',
    'my_bot_project.settings'
)

django.setup()

# ---------------- MODEL ----------------

from bot_app.models import UserQuery

# ---------------- BOT ----------------

TOKEN = os.getenv("BOT_TOKEN")

bot = telebot.TeleBot(
    TOKEN,
    parse_mode="HTML"
)

# ---------------- USER LANGUAGES ----------------

user_languages = {}

# ---------------- LANGUAGES ----------------

LANGUAGES = {

    "🇺🇸 English": {
        "code": "en",
        "name": "English"
    },

    "🇷🇺 Русский": {
        "code": "ru",
        "name": "Russian"
    },

    "🇰🇿 Қазақша": {
        "code": "kk",
        "name": "Kazakh"
    },

    "🇩🇪 Deutsch": {
        "code": "de",
        "name": "German"
    },

    "🇫🇷 Français": {
        "code": "fr",
        "name": "French"
    },

    "🇪🇸 Español": {
        "code": "es",
        "name": "Spanish"
    },

    "🇨🇳 中文": {
        "code": "zh-CN",
        "name": "Chinese"
    }

}

# ---------------- MAIN MENU ----------------

def main_keyboard():

    keyboard = types.ReplyKeyboardMarkup(
        resize_keyboard=True
    )

    keyboard.row(
        "🇺🇸 English",
        "🇷🇺 Русский"
    )

    keyboard.row(
        "🇰🇿 Қазақша",
        "🇩🇪 Deutsch"
    )

    keyboard.row(
        "🇫🇷 Français",
        "🇪🇸 Español"
    )

    keyboard.row(
        "🇨🇳 中文"
    )

    keyboard.row(
        "📚 FAQ",
        "ℹ️ About"
    )

    return keyboard

# ---------------- FAQ MENU ----------------

def faq_keyboard():

    keyboard = types.ReplyKeyboardMarkup(
        resize_keyboard=True
    )

    keyboard.row(
        "Help",
        "Features"
    )

    keyboard.row(
        "Commands",
        "Creator"
    )

    keyboard.row(
        "⬅️ Back"
    )

    return keyboard

# ---------------- START ----------------

@bot.message_handler(commands=["start"])
def start(message):

    bot.send_message(
        message.chat.id,
        "🌐 <b>Telegram Translator Bot</b>\n\n"
        "Select translation language:",
        reply_markup=main_keyboard()
    )

# ---------------- SETTINGS ----------------

@bot.message_handler(commands=["settings"])
def settings(message):

    bot.send_message(
        message.chat.id,
        "⚙️ <b>Select new language</b>",
        reply_markup=main_keyboard()
    )

# ---------------- FAQ ----------------

@bot.message_handler(func=lambda m: m.text == "📚 FAQ")
def faq_menu(message):

    bot.send_message(
        message.chat.id,
        "📚 <b>FAQ Menu</b>",
        reply_markup=faq_keyboard()
    )

# ---------------- ABOUT ----------------

@bot.message_handler(func=lambda m: m.text == "ℹ️ About")
def about(message):

    bot.send_message(
        message.chat.id,
        "🌐 <b>Telegram Translator Bot</b>\n\n"
        "Built with Python, Django and Telegram Bot API."
    )

# ---------------- FAQ ANSWERS ----------------

@bot.message_handler(func=lambda m: m.text == "Help")
def help_answer(message):

    bot.send_message(
        message.chat.id,
        "Send any message and I will translate it."
    )

@bot.message_handler(func=lambda m: m.text == "Features")
def features_answer(message):

    bot.send_message(
        message.chat.id,
        "• Translation\n"
        "• Multiple languages\n"
        "• Dashboard\n"
        "• Database storage\n"
        "• Admin panel"
    )

@bot.message_handler(func=lambda m: m.text == "Commands")
def commands_answer(message):

    bot.send_message(
        message.chat.id,
        "/start\n/settings"
    )

@bot.message_handler(func=lambda m: m.text == "Creator")
def creator_answer(message):

    bot.send_message(
        message.chat.id,
        "Created by Aziz Sovet."
    )

# ---------------- BACK ----------------

@bot.message_handler(func=lambda m: m.text == "⬅️ Back")
def back_menu(message):

    bot.send_message(
        message.chat.id,
        "⬅️ Main menu",
        reply_markup=main_keyboard()
    )

# ---------------- LANGUAGE SELECT ----------------

@bot.message_handler(
    func=lambda m: m.text in LANGUAGES
)
def set_language(message):

    selected = LANGUAGES[message.text]

    user_languages[message.from_user.id] = selected["code"]

    bot.send_message(
        message.chat.id,
        f"✅ <b>Language selected</b>\n\n"
        f"{message.text}"
    )

# ---------------- TRANSLATE ----------------

@bot.message_handler(
    func=lambda m: (
        m.text
        and
        m.text not in LANGUAGES
        and
        m.text not in [
            "📚 FAQ",
            "ℹ️ About",
            "Help",
            "Features",
            "Commands",
            "Creator",
            "⬅️ Back"
        ]
        and
        not m.text.startswith("/")
    )
)
def translate_message(message):

    try:

        target = user_languages.get(
            message.from_user.id,
            "en"
        )

        translated = GoogleTranslator(
            source="auto",
            target=target
        ).translate(message.text)

        UserQuery.objects.create(
            user_id=message.from_user.id,
            username=message.from_user.username or f"id_{message.from_user.id}",
            question=message.text,
            answer=translated
        )

        lang_name = "English"

        for item in LANGUAGES.values():

            if item["code"] == target:
                lang_name = item["name"]

        bot.send_message(
            message.chat.id,
            f"🌐 <b>Translation to {lang_name}</b>\n\n"
            f"{translated}"
        )

        print(
            f"{message.from_user.username} -> {target}"
        )

    except Exception as e:

        print(f"[ERROR] {e}")

        bot.send_message(
            message.chat.id,
            "❌ Translation error."
        )

# ---------------- RUN ----------------

if __name__ == "__main__":

    print("Bot started")

    bot.infinity_polling()