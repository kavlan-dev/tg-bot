import os
from tg_bot.config import Config
from dotenv import load_dotenv

from tg_bot.services.service import Services


def get_config():
    load_dotenv()
    return Config(
        token=os.getenv("TOKEN", ""),
        proxy_url=os.getenv("PROXY_URL"),
    )


def get_service():
    return Services()
