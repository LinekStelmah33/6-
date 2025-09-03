
from aiogram import Router, F
from aiogram.types import Message, FSInputFile
from app.services.files import read_text, image_path

router = Router()

@router.message(F.text.lower() == "правила и безопасность")
async def rules(m: Message):
    text = read_text("rules.md") or "Правила будут добавлены."
    img = image_path("safety_banner.png")
    if img:
        await m.answer_photo(FSInputFile(img), caption=text)
    else:
        await m.answer(text)
