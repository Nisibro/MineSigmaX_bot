import telebot
import re
import google.generativeai as genai
from telebot.types import ReplyKeyboardMarkup, KeyboardButton

# =========================
# TOKEN ЖӘНЕ API KEY
# =========================
TOKEN = "8895308848:AAGceMuLyM7uftCcPzo6cPKHFGNO_Y9OTQc"
GEMINI_API_KEY = "AQ.Ab8RN6JWW4_LCmbp4um8dBy4nNs9J6fxvuEhfrWsGuiytwEXwQ"

# =========================
# ИНИЦИАЛИЗАЦИЯ
# =========================
bot = telebot.TeleBot(TOKEN)

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-pro")

# =========================
# ПОРТФОЛИО
# =========================
portfolio = {
    "about": """
👤 О себе

Менің атым Ибрахим, жасым 12-де.
Қазіргі уақытта FTC жарысына дайындалып жүрмін.

Фактілер:
• Менің ең қорқатын фобиям – социофобия.
• Менің туған күнім – 28 маусым.
• Мен НЗМ мектебінде оқимын.
""",

    "goal": """
🎯 Моя цель

Мен бағдарламалауға келген себебім – үлгі тұтатын адамдарымның барлығы код жазуды жақсы меңгерген.
Сондықтан мен боттар мен сайттар жасауды үйреніп жүрмін.
""",

    "it": """
💻 Как я пришёл в IT

Менің IT саласына келу себебім – бағдарламалауды үйрену және робототехникамен айналысу.
Роботтарды тиімді басқару үшін код жазуды білу қажет болды.
""",

    "mentor": """
👨‍🏫 Мой ментор

Менің менторым – Айда мұғалім.
Ол маған қиын кезде көмектеседі және қателерден қорықпауға үйретті.
""",

    "progress": """
📈 Точка А → Точка Б

Оқуды бастаған кезде мен Python туралы ештеңе білмейтінмін.
Қазір Telegram-боттар мен ойындар жасай аламын.
""",

    "hobby": """
🎮 Хобби и интересы

• Обруч айналдырғанды ұнатамын.
• Мысығыма көңіл бөліп, онымен уақыт өткізгенді жақсы көремін.
""",

    "works": """
🏆 Мои лучшие работы

Төменде менің жасаған жобаларымның нәтижелері көрсетілген 👇
""",

    "github": """
🚧 GitHub бөлімі әзірге дайын емес.
"""
}

# =========================
# START
# =========================
@bot.message_handler(commands=["start"])
def start(message):
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    markup.row(KeyboardButton("👤 О себе"), KeyboardButton("🎯 Моя цель"))
    markup.row(KeyboardButton("💻 Как я пришёл в IT"), KeyboardButton("👨‍🏫 Мой ментор"))
    markup.row(KeyboardButton("📈 Точка А → Точка Б"), KeyboardButton("🎮 Хобби"))
    markup.row(KeyboardButton("🏆 Мои работы"), KeyboardButton("🔗 GitHub"))

    bot.send_message(
        message.chat.id,
        "🤖 Сәлем! Мен Ибрахимнің портфолио ботымын.",
        reply_markup=markup
    )

# =========================
# МӘЗІР ЖӘНЕ ЛОГИКА
# =========================
@bot.message_handler(func=lambda message: True)
def messages(message):
    text = message.text

    try:
        if text == "👤 О себе":
            bot.send_message(message.chat.id, portfolio["about"])

        elif text == "🎯 Моя цель":
            bot.send_message(message.chat.id, portfolio["goal"])

        elif text == "💻 Как я пришёл в IT":
            bot.send_message(message.chat.id, portfolio["it"])

        elif text == "👨‍🏫 Мой ментор":
            bot.send_message(message.chat.id, portfolio["mentor"])

        elif text == "📈 Точка А → Точка Б":
            bot.send_message(message.chat.id, portfolio["progress"])

        elif text == "🎮 Хобби":
            bot.send_message(message.chat.id, portfolio["hobby"])

        elif text == "🏆 Мои работы":
            # Алдымен кіріспе мәтінді жібереміз
            bot.send_message(message.chat.id, portfolio["works"])
            
            # 1️⃣ Turtle жобасының суреті (Экран 142520)
            try:
                with open("turtle.png", "rb") as photo1:
                    bot.send_photo(
                        message.chat.id, 
                        photo1, 
                        caption="1️⃣ Turtle жобалары\nАлғаш рет әртүрлі фигуралар мен суреттер салдым." \
                        "ссылка👉:https://capeducation.getcourse.ru/pl/teach/control/lesson/view?id=335569483&editMode=0"
                    )
            except FileNotFoundError:
                bot.send_message(message.chat.id, "❌ 1-ші сурет табылмады (turtle.jpg файлын тексеріңіз)")

            # 2️⃣ Dino ойынының суреті (Экран 142059)
            try:
                with open("dino.png", "rb") as photo2:
                    bot.send_photo(
                        message.chat.id, 
                        photo2, 
                        caption="2️⃣ Dino ойыны\nАлғашқы ойынымды толық аяқтадым." \
                        "ссылка👉:https://capeducation.getcourse.ru/pl/teach/control/lesson/view?id=335941303&editMode=0"
                    )
            except FileNotFoundError:
                bot.send_message(message.chat.id, "❌ 2-ші сурет табылмады (dino.png файлын тексеріңіз)")

            # 3️⃣ Telegram ауа райы боты (Экран 141451)
            try:
                with open("weather.png", "rb") as photo3:
                    bot.send_photo(
                        message.chat.id, 
                        photo3, 
                        caption="3️⃣ Telegram ауа райы боты\nЕң ұнаған жобаларымның бірі." \
                        "ссылка👉:https://capeducation.getcourse.ru/pl/teach/control/lesson/view?id=336194355"
                    )
            except FileNotFoundError:
                bot.send_message(message.chat.id, "❌ 3-ші сурет табылмады (weather.jpg файлын тексеріңіз)")

        elif text == "🔗 GitHub":
            bot.send_message(message.chat.id, portfolio["github"])

        elif re.search(r"\d+", text):
            bot.reply_to(message, "Ment сенің хабарламаңнан сан таптым 😊")

        else:
            prompt = f"""
Сен Ибрахимнің жеке портфолио көмекшісісің.

Мына ақпараттарды пайдалан:
{portfolio['about']}
{portfolio['goal']}
{portfolio['it']}
{portfolio['mentor']}
{portfolio['progress']}
{portfolio['hobby']}
{portfolio['works']}

Қазақ тілінде қысқа әрі достық жауап бер.
"""
            response = model.generate_content([prompt, text])
            bot.send_message(message.chat.id, response.text)

    except Exception as error:
        bot.send_message(message.chat.id, f"❌ Қате: {error}")

print("Бот іске қосылды!")
bot.infinity_polling()