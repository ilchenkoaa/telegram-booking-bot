from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def main_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="🏡 Обзор домиков")],
            [KeyboardButton(text="📞 Контакты")]
        ],
        resize_keyboard=True
    )

def houses_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="🏠 Большой дом")],
            [KeyboardButton(text="🏡 Малый дом")],
            [KeyboardButton(text="🌿 Баня")],
            [KeyboardButton(text="⬅️ Назад")]
        ],
        resize_keyboard=True
    )

def share_phone():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📱 Поделиться телефоном", request_contact=True)]
        ],
        resize_keyboard=True,
        one_time_keyboard=True
    )
