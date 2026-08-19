from telegram import (
    Bot,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    ReplyKeyboardMarkup,
    KeyboardButton
)

from config import TOKEN, CHAT_ID

from telegram.request import HTTPXRequest

request = HTTPXRequest(
    connect_timeout=30,
    read_timeout=30,
    write_timeout=30,
    pool_timeout=30
)

bot = Bot(
    TOKEN,
    request=request
)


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


import asyncio


async def send_log(text):
    try:

        await bot.send_message(

            chat_id=CHAT_ID,

            text=text,

            read_timeout=30,
            write_timeout=30,
            connect_timeout=30

        )


    except Exception as e:

        print(
            f"Ошибка отправки лога Telegram: {e}"
        )

        # не ломаем парсер
        await asyncio.sleep(1)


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
