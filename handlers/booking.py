from aiogram import Router
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from states import Booking
from keyboards import share_phone
import config

router = Router()

@router.message(text="✅ Забронировать этот дом")
async def ask_date(message: Message, state: FSMContext):
    await state.set_state(Booking.date)
    await message.answer("Введите желаемую дату заезда:")

@router.message(Booking.date)
async def ask_phone(message: Message, state: FSMContext):
    await state.update_data(date=message.text)
    await state.set_state(Booking.phone)
    await message.answer("Оставьте номер телефона:", reply_markup=share_phone())

@router.message(Booking.phone)
async def finish(message: Message, state: FSMContext):
    data = await state.get_data()
    phone = message.contact.phone_number if message.contact else message.text

    text = (
        "📩 Новая заявка\n\n"
        f"🏡 Домик: {data.get('house')}\n"
        f"📅 Дата: {data.get('date')}\n"
        f"📞 Телефон: {phone}"
    )

    await message.bot.send_message(config.8466377173, text)
    await message.answer("Спасибо! Мы свяжемся с вами.")
    await state.clear()
