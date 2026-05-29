import os
from tg_bot.config import Config
from dotenv import load_dotenv


def get_config():
    load_dotenv()
    return Config(
        token=os.getenv("TOKEN", ""),
        proxy_url=os.getenv("PROXY_URL"),
    )
