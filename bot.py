from telegram import (
    Bot,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    ReplyKeyboardMarkup,
    KeyboardButton
)

from telegram.request import HTTPXRequest

from config import TOKEN, CHAT_ID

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
                "📋 Найденные вакансии"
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
    try:

        await bot.send_message(

            chat_id=CHAT_ID,

            text=text

        )


    except Exception as e:

        print(
            "Ошибка отправки лога:",
            e
        )


async def send_welcome(update):
    await update.message.reply_text(

        """
🤖 Бот мониторинга вакансий ДОМ.РФ


Возможности:

🔎 Поиск QA вакансий

⏰ Автоматическая проверка

💾 Запоминание найденного

📋 Просмотр найденных вакансий


Выберите действие:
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


async def send_vacancies(update, vacancies):
    if not vacancies:
        await update.message.reply_text(

            "📋 Пока найденных вакансий нет"

        )

        return

    for vacancy in vacancies:
        keyboard = [

            [

                InlineKeyboardButton(

                    "🔎 Открыть вакансию",

                    url=vacancy["url"]

                )

            ]

        ]

        await update.message.reply_text(

            f"""

📋 Найденная вакансия


💼 {vacancy['title']}


📅 Найдена:

{vacancy['created']}

""",

            reply_markup=InlineKeyboardMarkup(

                keyboard

            )

        )
