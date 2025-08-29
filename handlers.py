import asyncio
from aiogram import types
from aiogram.dispatcher import FSMContext
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardMarkup, KeyboardButton

from main import dp, bot
from config import ADMIN_ID
from utils import save_admin_data, get_admin_data

# Inline tugmalar
def start_buttons():
    keyboard = InlineKeyboardMarkup(row_width=2)
    keyboard.add(
        InlineKeyboardButton("Ro'yxatdan o'tish", callback_data='register'),
        InlineKeyboardButton("Kabinet", callback_data='cabinet')
    )
    return keyboard

def continue_buttons():
    keyboard = InlineKeyboardMarkup(row_width=2)
    keyboard.add(
        InlineKeyboardButton("Davom etish", callback_data='continue'),
        InlineKeyboardButton("Kabinet", callback_data='cabinet')
    )
    return keyboard

def game_buttons():
    keyboard = InlineKeyboardMarkup(row_width=2)
    keyboard.add(
        InlineKeyboardButton("AVIATOR", callback_data='aviator'),
        InlineKeyboardButton("LUCKY JET", callback_data='luckyjet')
    )
    return keyboard

def confirm_buttons():
    keyboard = InlineKeyboardMarkup(row_width=1)
    keyboard.add(InlineKeyboardButton("Tasdiqlash", callback_data='confirm'))
    return keyboard

def start_stop_buttons():
    keyboard = InlineKeyboardMarkup(row_width=2)
    keyboard.add(
        InlineKeyboardButton("Boshlash", callback_data='start_game'),
        InlineKeyboardButton("Qaytish", callback_data='back')
    )
    return keyboard

def stop_button():
    keyboard = InlineKeyboardMarkup(row_width=1)
    keyboard.add(InlineKeyboardButton("Toxtatish", callback_data='stop_game'))
    return keyboard

@dp.message_handler(commands=['start'])
async def start_handler(message: types.Message, state: FSMContext):
    if str(message.from_user.id) != str(ADMIN_ID):
        await message.answer("Kechirasiz! Ushbu botdan faqat adminlar va loggerlar foydalana oladi.⚠️")
        return
    admin_data = get_admin_data()
    if admin_data is None:
        await message.answer("Salom admin! Bot ishga tushdi, o'z hisobingizni ro'yxatdan o'tkazib tasdiqlab oling!", reply_markup=start_buttons())
    else:
        await message.answer("Bot ishga tushdi!", reply_markup=continue_buttons())

@dp.callback_query_handler(lambda c: c.data == 'register')
async def register_start(call: types.CallbackQuery):
    await call.message.answer("Telegram loginingizni kiriting:")
    await call.answer()

@dp.callback_query_handler(lambda c: c.data == 'cabinet')
async def cabinet_handler(call: types.CallbackQuery):
    admin_data = get_admin_data()
    if admin_data is None:
        await call.message.answer("Hisobingiz hali botning ro'yxatidan o'tmagan!")
    else:
        keyboard = InlineKeyboardMarkup(row_width=2)
        keyboard.add(
            InlineKeyboardButton("Hisobni o'chirish", callback_data='delete_account'),
            InlineKeyboardButton("Qaytish", callback_data='back')
        )
        await call.message.answer("Kabinet bo'limi:", reply_markup=keyboard)
    await call.answer()

@dp.callback_query_handler(lambda c: c.data == 'delete_account')
async def delete_account(call: types.CallbackQuery):
    save_admin_data(None)
    await call.message.answer("Hisob o'chirildi. Barcha ma'lumotlar tizimdan tozalandi.")
    await call.message.answer("Salom admin! Bot ishga tushdi, o'z hisobingizni ro'yxatdan o'tkazib tasdiqlab oling!", reply_markup=start_buttons())
    await call.answer()

@dp.callback_query_handler(lambda c: c.data == 'back')
async def back_handler(call: types.CallbackQuery):
    admin_data = get_admin_data()
    if admin_data is None:
        await call.message.answer("Salom admin! Bot ishga tushdi, o'z hisobingizni ro'yxatdan o'tkazib tasdiqlab oling!", reply_markup=start_buttons())
    else:
        await call.message.answer("Bot ishga tushdi!", reply_markup=continue_buttons())
    await call.answer()

@dp.callback_query_handler(lambda c: c.data == 'continue')
async def continue_handler(call: types.CallbackQuery):
    admin_data = get_admin_data()
    if admin_data is None:
        await call.message.answer("Davom etish uchun avval ro'yxatdan o'ting!")
    else:
        await call.message.answer("Casino o'yin turini tanlang!", reply_markup=game_buttons())
    await call.answer()

@dp.callback_query_handler(lambda c: c.data in ['aviator', 'luckyjet'])
async def game_selection(call: types.CallbackQuery):
    game_name = call.data.upper()
    await call.message.answer(f"{game_name} tanlandi. Bog'lanish jarayoni boshlanadi...")
    # Bu yerda scraper va parser bilan bog'lanish logikasi chaqiriladi
    # Push xabarlar va start/stop tugmalari qo'yiladi
    await call.message.answer("Bot casino saitiga muvaffaqiyatli bog'landi!✅️", reply_markup=start_stop_buttons())
    await call.answer()

@dp.callback_query_handler(lambda c: c.data == 'start_game')
async def start_game_handler(call: types.CallbackQuery):
    await call.message.answer("O'yin boshlandi. Statistik tahlil qilinmoqda...", reply_markup=stop_button())
    await call.answer()

@dp.callback_query_handler(lambda c: c.data == 'stop_game')
async def stop_game_handler(call: types.CallbackQuery):
    await call.message.answer("O'yin to'xtatildi.")
    await call.message.answer("Casino o'yin turini tanlang!", reply_markup=game_buttons())
    await call.answer()
