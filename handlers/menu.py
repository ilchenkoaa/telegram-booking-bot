from aiogram import Router
from aiogram.types import Message
from keyboards import houses_menu, main_menu

router = Router()

@router.message(text="🏡 Обзор домиков")
async def houses(message: Message):
    await message.answer("Выберите домик:", reply_markup=houses_menu())

@router.message(text="⬅️ Назад")
async def back(message: Message):
    await message.answer("Главное меню:", reply_markup=main_menu())
