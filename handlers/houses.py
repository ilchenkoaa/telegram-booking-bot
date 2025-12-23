from aiogram import Router
from aiogram.types import Message, InputMediaPhoto, ReplyKeyboardMarkup, KeyboardButton
from aiogram.fsm.context import FSMContext

router = Router()

async def send_album(message, folder, title, state):
    media = []
    for i in range(1, 5):
        try:
            media.append(
                InputMediaPhoto(media=open(f"photos/{folder}/{i}.jpg", "rb"))
            )
        except FileNotFoundError:
            pass

    await message.answer_media_group(media=media)

    await message.answer(
        f"{title}\n\nХотите забронировать?",
        reply_markup=ReplyKeyboardMarkup(
            keyboard=[[KeyboardButton(text="✅ Забронировать этот дом")]],
            resize_keyboard=True
        )
    )

    await state.update_data(house=title)

@router.message(text="🏠 Большой дом")
async def big(message: Message, state: FSMContext):
    await send_album(message, "big", "🏠 Большой дом", state)

@router.message(text="🏡 Малый дом")
async def small(message: Message, state: FSMContext):
    await send_album(message, "small", "🏡 Малый дом", state)

@router.message(text="🌿 Баня")
async def sauna(message: Message, state: FSMContext):
    await send_album(message, "sauna", "🌿 Баня", state)
