import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

API_TOKEN = "8380428606:AAF9T7grXQtpj1IkoNh7mLN-JKH3uKSihBA"  # BotFather bergan tokenni shu yerga yoz

# Bot yaratamiz
bot = Bot(token=API_TOKEN)

# Dispatcher yaratishda botni berish shart
dp = Dispatcher()

# /start buyrug'iga javob
@dp.message(Command("start"))
async def start_handler(message: types.Message):
    await message.answer("Salom men Gap qaytaruvchi botman")

# Har qanday xabarni qaytaradigan handler
@dp.message()
async def echo_handler(message: types.Message):
    await message.answer(message.text)

async def main():
    # Pollingni bot bilan birga ishga tushirish
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
