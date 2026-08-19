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

    get_status

)


from scheduler import (

    start_scheduler,

    check_vacancies

)


from bot import send_welcome




async def start(update, context):


    await send_welcome(
        update
    )





async def status(update, context):


    await update.message.reply_text(

f"""
📊 Статус бота


🟢 Состояние:
работает


🕒 Последний обход:

{get_status('last_check')}


⏭ Следующий обход:

{get_status('next_check')}


📌 Последний результат:

{get_status('last_result')}


💾 Всего сохранено вакансий:

{count_vacancies()}

"""
    )





async def scan(update, context):


    await update.message.reply_text(

        "🔎 Запускаю принудительный обход..."

    )


    result = await check_vacancies()



    await update.message.reply_text(

        f"""
✅ Обход завершен


🆕 Новых вакансий:

{result}

"""
    )






async def help_command(update, context):


    await update.message.reply_text(

"""
ℹ️ Возможности бота


🔎 Проверка вакансий

Ищет:
• QA
• QA Engineer
• Тестировщик
• Инженер тестирования


⏰ Автоматический режим

Проверка каждые 12 часов


💾 Память

Уже найденные вакансии повторно не отправляются


Команды:


/scan

🔎 Запустить проверку сейчас


/status

📊 Показать состояние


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



    app = Application.builder()\
        .token(TOKEN)\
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