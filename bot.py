from telegram import (
    Bot,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    ReplyKeyboardMarkup,
    KeyboardButton
)

from config import TOKEN, CHAT_ID


bot = Bot(TOKEN)



def main_keyboard():

    keyboard = [

        [
            KeyboardButton(
                "🔎 Проверить сейчас"
            )
        ],

        [
            KeyboardButton(
                "📊 Статус бота"
            )
        ],

        [
            KeyboardButton(
                "ℹ️ Помощь"
            )
        ]

    ]


    return ReplyKeyboardMarkup(

        keyboard,

        resize_keyboard=True

    )



async def send_log(text):

    await bot.send_message(

        chat_id=CHAT_ID,

        text=text

    )



async def send_welcome(update):

    await update.message.reply_text(

        """
🤖 Бот мониторинга вакансий ДОМ.РФ запущен


Что умею:

🔎 Ищу вакансии:
- QA
- QA Engineer
- Тестировщик
- Инженер тестирования


⏰ Проверяю сайт каждые 12 часов

💾 Запоминаю уже найденные вакансии

📢 Присылаю только новые


Используй кнопки ниже 👇
        """,

        reply_markup=main_keyboard()

    )




async def send_vacancy(vacancy):


    keyboard = [

        [

            InlineKeyboardButton(

                "🔎 Открыть вакансию",

                url=vacancy["url"]

            )

        ]

    ]


    await bot.send_message(

        chat_id=CHAT_ID,

        text=f"""

🆕 Новая вакансия ДОМ.РФ


💼 {vacancy['title']}


🤖 Найдена автоматически

""",

        reply_markup=InlineKeyboardMarkup(
            keyboard
        )

    )