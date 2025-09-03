
from aiogram import Router, F
from aiogram.types import Message, FSInputFile
from app.services.files import read_json, image_path

router = Router()

@router.message(F.text.lower() == "как добраться")
async def access(m: Message):
    data = read_json("access.json")
    auto = data.get("car", "")
    transit = data.get("transit", "")
    walk = data.get("walk", "")
    text = (f"🚗 Авто\n{auto}\n\n"
            f"🚌 Общественный транспорт\n{transit}\n\n"
            f"🚶 Пешком\n{walk}\n\n"
            f"ℹ️ Расписания меняются — проверяйте у перевозчиков.")
    img = image_path("trailhead.jpg")
    map_img = image_path("map_thumb.png")
    if img:
        await m.answer_photo(FSInputFile(img), caption=text)
    else:
        await m.answer(text)
    if map_img:
        await m.answer_photo(FSInputFile(map_img))
