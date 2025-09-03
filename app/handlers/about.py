
from aiogram import Router, F
from aiogram.types import Message, FSInputFile
from app.services.files import read_text, image_path

router = Router()

@router.message(F.text.lower() == "о проекте / источники")
async def about(m: Message):
    text = read_text("about.md") or "Неофициальный учебный бот."
    img = image_path("about_logo.png")
    if img:
        await m.answer_photo(FSInputFile(img), caption=text)
    else:
        await m.answer(text)
