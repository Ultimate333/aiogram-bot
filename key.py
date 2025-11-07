from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from aiogram import Bot, Dispatcher, types


bot = Bot(token="8415233083:AAEzj6btwH0SfrQ8Lod38CyhqMVbWXdlYVk")

catalog = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="перевод слов", callback_data="start1")],
])