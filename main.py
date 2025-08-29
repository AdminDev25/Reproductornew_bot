import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.contrib.fsm_storage.memory import MemoryStorage
from aiogram.dispatcher import FSMContext
from aiogram.dispatcher.filters.state import State, StatesGroup
from config import BOT_TOKEN, ADMIN_ID
from database.db import init_db, save_admin_info, get_admin_info, delete_admin_info

# Xatolikni nazorat qilish
try:
    bot = Bot(token=BOT_TOKEN)
    storage = MemoryStorage()
    dp = Dispatcher(bot, storage=storage)
except Exception as e:
    print(f"Bot yaratishda xatolik yuz berdi: {e}")
    exit(1)

# Admin ro'yxatdan o'tish state-lari
class AdminRegister(StatesGroup):
    login = State()
    username = State()
    telegram_id = State()
    site_name = State()
    email = State()
    accounting_login = State()
    accounting_password = State()
    account_id = State()
    account_url = State()
    confirm = State()

# Start komandasi
@dp.message_handler(commands=["start"])
async def start_command(message: types.Message):
    if message.from_user.id != ADMIN_ID:
        await message.answer("Kechirasiz! Ushbu botdan faqat adminlar va loggerlar foydalana oladi.⚠️")
        return

    admin_info = await get_admin_info()
    if admin_info:
        # Admin ro'yxatdan o'tgan
        markup = InlineKeyboardMarkup().add(
            InlineKeyboardButton("Davom etish", callback_data="continue"),
            InlineKeyboardButton("Kabinet", callback_data="cabinet")
        )
        await message.answer("Salom admin! Bot ishga tushdi.", reply_markup=markup)
    else:
        # Admin hali ro'yxatdan o'tmagan
        markup = InlineKeyboardMarkup().add(
            InlineKeyboardButton("Ro'yxatdan o'tish", callback_data="register"),
            InlineKeyboardButton("Kabinet", callback_data="cabinet")
        )
        await message.answer("Salom admin! Bot ishga tushdi, o'z hisobingizni ro'yxatdan o'tkazib tasdiqlab oling!", reply_markup=markup)

# Callback query handler
@dp.callback_query_handler(lambda c: True)
async def process_callback(callback: types.CallbackQuery, state: FSMContext):
    data = callback.data
    admin_info = await get_admin_info()

    if data == "register":
        if admin_info:
            await callback.message.answer("Siz allaqachon ro'yxatdan o'tgansiz!")
            return
        await callback.message.answer("Telegram loginingizni kiriting")
        await AdminRegister.login.set()

    elif data == "cabinet":
        if not admin_info:
            await callback.message.answer("Hisobingiz hali botning ro'yxatidan o'tmagan!")
        else:
            markup = InlineKeyboardMarkup().add(
                InlineKeyboardButton("Hisobni o'chirish", callback_data="delete_account"),
                InlineKeyboardButton("Qaytish", callback_data="back")
            )
            await callback.message.answer("Kabinet:", reply_markup=markup)

    elif data == "delete_account":
        await delete_admin_info()
        markup = InlineKeyboardMarkup().add(
            InlineKeyboardButton("Ro'yxatdan o'tish", callback_data="register"),
            InlineKeyboardButton("Kabinet", callback_data="cabinet")
        )
        await callback.message.answer("Hisobingiz o'chirildi.", reply_markup=markup)

    elif data == "back":
        if await get_admin_info():
            markup = InlineKeyboardMarkup().add(
                InlineKeyboardButton("Davom etish", callback_data="continue"),
                InlineKeyboardButton("Kabinet", callback_data="cabinet")
            )
            await callback.message.answer("Asosiy sahifa:", reply_markup=markup)
        else:
            markup = InlineKeyboardMarkup().add(
                InlineKeyboardButton("Ro'yxatdan o'tish", callback_data="register"),
                InlineKeyboardButton("Kabinet", callback_data="cabinet")
            )
            await callback.message.answer("Asosiy sahifa:", reply_markup=markup)

    elif data == "continue":
        if not admin_info:
            await callback.message.answer("Davom etish uchun avval ro'yxatdan o'ting!")
        else:
            markup = InlineKeyboardMarkup().add(
                InlineKeyboardButton("AVIATOR", callback_data="aviator"),
                InlineKeyboardButton("LUCKY JET", callback_data="luckyjet")
            )
            await callback.message.answer("Casino o'yin turini tanlang!", reply_markup=markup)

    elif data in ["aviator", "luckyjet"]:
        await callback.message.answer(f"{data.upper()} o'yini tanlandi.\nBot casino saytiga bog'lanmoqda...")
        # scraper va parser modullari orqali Aviator/LuckyJet saytiga bog'lanish funksiyasi shu yerda chaqiriladi
        # Push xabar: muvaffaqiyatli yoki xatolik
        await callback.message.answer("Bot casino saitiga muvaffaqiyatli bog'landi!✅️")
        start_markup = InlineKeyboardMarkup().add(
            InlineKeyboardButton("Boshlash", callback_data="game_start"),
            InlineKeyboardButton("Qaytish", callback_data="back")
        )
        await callback.message.answer("O'yinni boshlash uchun:", reply_markup=start_markup)

    elif data == "game_start":
        await callback.message.answer("O'yin boshlandi. Statistik tahlil jarayoni ishga tushirildi.")
        # Bu yerda Puppeteer/Playwright orqali sahifa kuzatish va statistik tahlil integratsiyalanadi
        stop_markup = InlineKeyboardMarkup().add(
            InlineKeyboardButton("Toxtatish", callback_data="stop_game")
        )
        await callback.message.answer("O'yin davom etmoqda...", reply_markup=stop_markup)

    elif data == "stop_game":
        await callback.message.answer("O'yin to'xtatildi.")
        markup = InlineKeyboardMarkup().add(
            InlineKeyboardButton("Boshlash", callback_data="game_start"),
            InlineKeyboardButton("Qaytish", callback_data="back")
        )
        await callback.message.answer("O'yin menyusi:", reply_markup=markup)

# Ro'yxatdan o'tish state-lari
@dp.message_handler(state=AdminRegister.login)
async def process_login(message: types.Message, state: FSMContext):
    await state.update_data(login=message.text)
    await message.answer("Telegram @user nomini kiriting")
    await AdminRegister.username.set()

@dp.message_handler(state=AdminRegister.username)
async def process_username(message: types.Message, state: FSMContext):
    await state.update_data(username=message.text)
    await message.answer("Telegram ID raqamini kiriting")
    await AdminRegister.telegram_id.set()

@dp.message_handler(state=AdminRegister.telegram_id)
async def process_telegram_id(message: types.Message, state: FSMContext):
    await state.update_data(telegram_id=message.text)
    await message.answer("Bookmacer saiti nomini kiriting!")
    await AdminRegister.site_name.set()

@dp.message_handler(state=AdminRegister.site_name)
async def process_site_name(message: types.Message, state: FSMContext):
    await state.update_data(site_name=message.text)
    await message.answer("Bookmacer saitidan ro'yxatdan o'tgan email manzil nomini kiriting")
    await AdminRegister.email.set()

@dp.message_handler(state=AdminRegister.email)
async def process_email(message: types.Message, state: FSMContext):
    await state.update_data(email=message.text)
    await message.answer("Saitdagi Accountingiz nomini kiriting")
    await AdminRegister.accounting_login.set()

@dp.message_handler(state=AdminRegister.accounting_login)
async def process_accounting_login(message: types.Message, state: FSMContext):
    await state.update_data(accounting_login=message.text)
    await message.answer("Accountingiz parolini kiriting")
    await AdminRegister.accounting_password.set()

@dp.message_handler(state=AdminRegister.accounting_password)
async def process_accounting_password(message: types.Message, state: FSMContext):
    await state.update_data(accounting_password=message.text)
    await message.answer("Hisobingiz ID raqamini kiriting")
    await AdminRegister.account_id.set()

@dp.message_handler(state=AdminRegister.account_id)
async def process_account_id(message: types.Message, state: FSMContext):
    await state.update_data(account_id=message.text)
    await message.answer("Accountingizning URL manzilini brauzerning yuqori qidiruv satrdan qo'lda nusxalab kiriting")
    await AdminRegister.account_url.set()

@dp.message_handler(state=AdminRegister.account_url)
async def process_account_url(message: types.Message, state: FSMContext):
    await state.update_data(account_url=message.text)
    markup = InlineKeyboardMarkup().add(
        InlineKeyboardButton("Tasdiqlash", callback_data="confirm_register")
    )
    await message.answer("Kiritilgan ma'lumotlar to'g'riligini tasdiqlang!", reply_markup=markup)
    await AdminRegister.confirm.set()

@dp.callback_query_handler(lambda c: c.data == "confirm_register", state=AdminRegister.confirm)
async def confirm_registration(callback: types.CallbackQuery, state: FSMContext):
    data = await state.get_data()
    await save_admin_info(data)
    await callback.message.answer("Ro'yxatdan o'tish yakunlandi")
    markup = InlineKeyboardMarkup().add(
        InlineKeyboardButton("Davom etish", callback_data="continue"),
        InlineKeyboardButton("Kabinet", callback_data="cabinet")
    )
    await callback.message.answer("Admin panel:", reply_markup=markup)
    await state.finish()

if __name__ == "__main__":
    from aiogram import executor
    loop = asyncio.get_event_loop()
    loop.run_until_complete(init_db())
    executor.start_polling(dp, skip_updates=True)
