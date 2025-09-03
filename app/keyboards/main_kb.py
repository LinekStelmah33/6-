
from aiogram.utils.keyboard import ReplyKeyboardMarkup, KeyboardButton

def main_kb() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        resize_keyboard=True,
        keyboard=[
            [KeyboardButton(text="Сегодня на тропе"), KeyboardButton(text="Как добраться")],
            [KeyboardButton(text="Маршруты"), KeyboardButton(text="ООПТ по пути")],
            [KeyboardButton(text="Правила и безопасность"), KeyboardButton(text="О проекте / источники")]
        ]
    )
