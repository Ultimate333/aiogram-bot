import asyncio
from deep_translator import GoogleTranslator
from aiogram import Bot, Dispatcher, types, F, Router
from aiogram.filters import Command
from key import catalog

router = Router()
translator = GoogleTranslator(source='ru', target='en')

@router.message(Command("start"))
async def start_handler(message: types.Message):
    await message.answer("Привет!", reply_markup=catalog)

@router.message(Command("help"))
async def help_handler(message: types.Message):  
    await message.answer("Это бот")

@router.callback_query(F.data == "start1")
async def start2(callback: types.CallbackQuery):
  await callback.message.answer("введи слово для перевода")
  
@router.message(F.text)
async def text_handler(message: types.Message):
    await message.answer(f"Перевод: {translator.translate(message.text)}")
