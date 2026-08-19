from telegram.ext import (

    Application,

    CommandHandler,

    MessageHandler,

    filters

)

from config import TOKEN

from database import (

    init_db,

    count_vacancies,

    get_status,

    get_last_vacancies

)

from scheduler import (

    start_scheduler,

    check_vacancies

)

from bot import (

    send_welcome,

    send_vacancies

)


async def start(update, context):
    await send_welcome(update)


async def status(update, context):
    await update.message.reply_text(

        f"""
📊 Статус бота


🟢 Работает


Последний обход:

{get_status('last_check')}


Следующий обход:

{get_status('next_check')}


Последний результат:

{get_status('last_result')}


Всего вакансий:

{count_vacancies()}

"""

    )


async def scan(update, context):
    await update.message.reply_text(

        "🔎 Запускаю проверку..."

    )

    result = await check_vacancies()

    await update.message.reply_text(

        f"""

✅ Проверка завершена


🆕 Новых вакансий:

{result}

"""

    )


async def vacancies(update, context):
    data = get_last_vacancies(
        5
    )

    await send_vacancies(

        update,

        data

    )


async def help_command(update, context):
    await update.message.reply_text(

        """
        ℹ️ Команды:
        
        
        /scan
        
        🔎 Проверить сайт сейчас
        
        
        /status
        
        📊 Статус
        
        
        /vacancies
        
        📋 Найденные вакансии
        
        
        /help
        
        ℹ️ Помощь
        
        """

    )


async def button_handler(update, context):
    text = update.message.text

    if text == "🔎 Проверить сейчас":

        await scan(
            update,
            context
        )



    elif text == "📋 Найденные вакансии":

        await vacancies(

            update,

            context

        )



    elif text == "📊 Статус бота":

        await status(
            update,
            context
        )



    elif text == "ℹ️ Помощь":

        await help_command(

            update,

            context

        )


def main():
    init_db()

    start_scheduler()

    app = Application.builder() \
        .token(TOKEN) \
        .build()

    app.add_handler(

        CommandHandler(

            "start",

            start

        )

    )

    app.add_handler(

        CommandHandler(

            "status",

            status

        )

    )

    app.add_handler(

        CommandHandler(

            "scan",

            scan

        )

    )

    app.add_handler(

        CommandHandler(

            "vacancies",

            vacancies

        )

    )

    app.add_handler(

        CommandHandler(

            "help",

            help_command

        )

    )

    app.add_handler(

        MessageHandler(

            filters.TEXT & ~filters.COMMAND,

            button_handler

        )

    )

    print(
        "BOT STARTED"
    )

    app.run_polling()


if __name__ == "__main__":
    main()
