import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from h import router
from key import bot

dp = Dispatcher()

async def main():
    dp.include_router(router)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())