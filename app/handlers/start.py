
from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message
from app.keyboards.main_kb import main_kb

router = Router()

@router.message(CommandStart())
async def start(m: Message):
    await m.answer(
        "Привет! Это неофициальный демо‑бот ‘Шесть озёр’. Чем помочь?",
        reply_markup=main_kb(),
    )
