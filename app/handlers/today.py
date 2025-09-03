
from aiogram import Router, F
from aiogram.types import Message, FSInputFile
from app.services.files import read_json, image_path
from app.services.schedule import open_status

router = Router()

@router.message(F.text.lower() == "сегодня на тропе")
async def today(m: Message):
    cfg = read_json("hours.json")
    state, hours = open_status(cfg)
    note = "\n" + "\n".join(cfg.get("notes", [])) if cfg.get("notes") else ""
    text = f"Сейчас: {state}.\n{hours}{note}"
    img = image_path("hero_trail.jpg")
    if img:
        await m.answer_photo(FSInputFile(img), caption=text)
    else:
        await m.answer(text)
