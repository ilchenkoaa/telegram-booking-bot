from aiogram import Router
from aiogram.types import Message
from keyboards import main_menu

router = Router()

@router.message(commands=["start"])
async def start(message: Message):
    await message.answer(
        "Добро пожаловать в Forest Time 🌲\nВыберите действие:",
        reply_markup=main_menu()
    )
