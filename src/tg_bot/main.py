import asyncio

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.client.session.aiohttp import AiohttpSession
from aiogram.enums import ParseMode
from aiogram.filters import Command, CommandStart
from aiogram.types import Message

from tg_bot.depends import get_config, get_service

dp = Dispatcher()


@dp.message(CommandStart())
async def command_start_handler(msg: Message) -> None:
    text = """
*Телеграм бот*

/start - начать работу с ботом
/dog - случайное фото с собакой
/help - справка по командам
"""
    await msg.answer(text)


@dp.message(Command("help"))
async def command_help_handler(msg: Message) -> None:
    text = """
*Справка по командам*

/start - начать работу с ботом
/dog - случайное фото с собакой
/help - эта справка
"""
    await msg.answer(text)


@dp.message(Command("dog"))
async def command_dog_handler(msg: Message) -> None:
    try:
        image_url = await get_service().get_random_dog_image()
        if not image_url:
            await msg.answer("Не удалось получить изображение. Попробуйте позже.")
            return
        await msg.answer_photo(image_url)
    except Exception as e:
        await msg.answer(f"Произошла ошибка: {e}. Попробуйте позже.")


@dp.message()
async def echo_handler(msg: Message) -> None:
    txt = msg.text
    if not txt:
        await msg.answer("Хорошая попытка!")
        return
    await msg.answer(f"Вы сказали: {msg.text}")


async def run():
    cfg = get_config()
    TOKEN = cfg.get_token()
    if TOKEN == "":
        print("TOKEN не указан")
        return

    PROXY_URL = cfg.get_proxy_url()

    try:
        session = AiohttpSession(PROXY_URL)
        bot = Bot(TOKEN, session, DefaultBotProperties(parse_mode=ParseMode.MARKDOWN))
        print("Бот запущен...")
        await dp.start_polling(bot)
    except Exception as e:
        print(f"Произошла ошибка: {e}")


def main():
    asyncio.run(run())


if __name__ == "__main__":
    main()
