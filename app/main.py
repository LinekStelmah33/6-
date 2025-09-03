
import asyncio, logging
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage
from dotenv import load_dotenv
from app.config import Settings
from app.handlers import start, today, access, routes, rules, about

async def main():
    load_dotenv()
    cfg = Settings.from_env()
    bot = Bot(cfg.bot_token)
    dp = Dispatcher(storage=MemoryStorage())
    dp.include_router(start.router)
    dp.include_router(today.router)
    dp.include_router(access.router)
    dp.include_router(routes.router)
    dp.include_router(rules.router)
    dp.include_router(about.router)
    await dp.start_polling(bot)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
