import asyncio

from datetime import datetime, timedelta

from apscheduler.schedulers.background import BackgroundScheduler

from config import CHECK_INTERVAL

from parser import parse_vacancies

from database import *

from bot import (
    send_log,
    send_vacancy
)

lock = False


async def check_vacancies():
    global lock

    if lock:
        await send_log(
            "⏳ Проверка уже выполняется"
        )

        return 0

    lock = True

    try:

        await send_log(
            "🚀 Начинаю проверку вакансий"
        )

        vacancies = await parse_vacancies(
            send_log
        )

        new = 0

        await send_log(
            "💾 Проверяю базу данных"
        )

        for vacancy in vacancies:

            if not vacancy_exists(
                    vacancy["id"]
            ):
                await send_log(
                    "📝 Новая вакансия найдена"
                )

                await send_vacancy(
                    vacancy
                )

                save_vacancy(
                    vacancy
                )

                await send_log(
                    "💾 Вакансия записана в базу"
                )

                new += 1

        now = datetime.now()

        set_status(
            "last_check",
            now.strftime(
                "%d.%m.%Y %H:%M"
            )
        )

        set_status(
            "last_result",
            f"Новых: {new}"
        )

        set_status(
            "next_check",

            (
                    now +
                    timedelta(
                        hours=CHECK_INTERVAL
                    )

            ).strftime(
                "%d.%m.%Y %H:%M"
            )
        )

        await send_log(
            f"🏁 Проверка завершена. Новых вакансий: {new}"
        )

        return new



    finally:

        lock = False


def start_scheduler():
    scheduler = BackgroundScheduler()

    scheduler.add_job(

        lambda:
        asyncio.run(
            check_vacancies()
        ),

        "interval",

        hours=CHECK_INTERVAL

    )

    scheduler.start()
