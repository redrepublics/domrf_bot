from playwright.async_api import async_playwright
import asyncio


URL = "https://дом.рф/career/vacancies/?type=it"


KEYWORDS = [

    "QA",
    "qa",
    "Тестировщик",
    "Инженер тестирования",
    "QA Engineer",
    "Test Engineer",
    "Automation QA",
    "Manual QA"

]



async def click_show_more(page, log):

    """
    Нажимает кнопку "Показать еще",
    пока она существует
    """

    counter = 0


    while True:


        try:

            # ищем кнопку
            button = page.get_by_text(
                "Показать еще",
                exact=True
            )


            # проверяем есть ли она
            if await button.count() == 0:

                await log(
                    "✅ Кнопки 'Показать еще' больше нет"
                )

                break



            await log(
                "🔽 Найдена кнопка 'Показать еще'"
            )


            # запоминаем количество ссылок
            before = await page.locator(
                "a"
            ).count()



            await button.click()



            await log(
                "⏳ Жду загрузку новых вакансий..."
            )



            # ждем появления новых элементов
            for _ in range(20):

                await asyncio.sleep(1)


                after = await page.locator(
                    "a"
                ).count()


                if after > before:

                    break



            after = await page.locator(
                "a"
            ).count()



            counter += 1


            await log(
                f"📄 Загружено страниц: {counter}. "
                f"Элементов: {after}"
            )



            # защита от бесконечного цикла
            if after <= before:


                await log(
                    "⚠️ Новые вакансии больше не появились"
                )

                break



        except Exception as e:


            await log(
                f"⚠️ Ошибка кнопки 'Показать еще': {e}"
            )

            break





async def parse_vacancies(log):


    result=[]


    await log(
        "🔌 Подключаюсь к сайту ДОМ.РФ"
    )


    async with async_playwright() as p:


        browser = await p.chromium.launch(
            headless=True
        )


        page = await browser.new_page()



        await log(
            "🌐 Открываю страницу вакансий"
        )


        await page.goto(
            URL,
            wait_until="networkidle"
        )



        await log(
            "📋 Проверяю наличие кнопки 'Показать еще'"
        )


        await click_show_more(
            page,
            log
        )



        await log(
            "📚 Все вакансии загружены. Начинаю анализ"
        )



        links = await page.locator(
            "a"
        ).evaluate_all(
            """
            elements => elements.map(
                e => ({
                    text:e.innerText,
                    href:e.href
                })
            )
            """
        )



        await log(
            f"🔎 Всего элементов найдено: {len(links)}"
        )



        checked = set()



        for link in links:


            title = (
                link["text"]
                .strip()
            )


            href = link["href"]



            if not title:

                continue



            if href in checked:

                continue


            checked.add(href)



            for keyword in KEYWORDS:


                if keyword.lower() in title.lower():


                    result.append({

                        "id": href,

                        "title": title,

                        "url": href

                    })


                    await log(
                        f"🎯 Найдена подходящая вакансия: {title}"
                    )


                    break




        await browser.close()



    await log(
        f"✅ Поиск завершен. Подходящих вакансий: {len(result)}"
    )



    return result