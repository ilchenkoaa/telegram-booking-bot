import asyncio
from aiogram import Bot, Dispatcher
import config

from handlers import start, menu, houses, booking

async def main():
    bot = Bot(token=config.BOT_TOKEN)
    dp = Dispatcher()

    dp.include_router(start.router)
    dp.include_router(menu.router)
    dp.include_router(houses.router)
    dp.include_router(booking.router)

    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
