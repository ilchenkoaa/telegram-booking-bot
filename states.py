from aiogram.fsm.state import State, StatesGroup

class Booking(StatesGroup):
    date = State()
    phone = State()
