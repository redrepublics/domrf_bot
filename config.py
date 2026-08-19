import os

from dotenv import load_dotenv


load_dotenv()


TOKEN = os.getenv(
    "TELEGRAM_TOKEN"
)


CHAT_ID = os.getenv(
    "CHAT_ID"
)


CHECK_INTERVAL = int(
    os.getenv(
        "CHECK_INTERVAL",
        12
    )
)