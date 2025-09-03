
from aiogram import Router, F
from aiogram.types import Message, FSInputFile
from app.services.files import read_json, image_path

router = Router()

@router.message(F.text.lower() == "маршруты")
async def routes(m: Message):
    routes = read_json("routes.json") or []
    if not routes:
        await m.answer("Маршруты будут добавлены позже.")
        return
    for r in routes:
        photo_name = r.get("photo")
        caption = (f"{r['name']} — {r.get('distance_km','?')} км, сложность: {r.get('difficulty','?')}\n"
                   f"Старт: {r.get('start',{}).get('title','?')}\n"
                   f"Особенности: {', '.join(r.get('highlights', []))}")
        img = image_path(photo_name) if photo_name else None
        if img:
            await m.answer_photo(FSInputFile(img), caption=caption)
        else:
            await m.answer(caption)
