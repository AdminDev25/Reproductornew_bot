from utils import save_admin_to_db, get_admin_by_telegram_id

class Register:
    def __init__(self, bot, db):
        self.bot = bot
        self.db = db

    async def start_registration(self, message):
        admin_id = message.from_user.id
        existing_admin = get_admin_by_telegram_id(self.db, admin_id)
        if existing_admin:
            await self.bot.send_message(admin_id, "Siz allaqachon ro'yxatdan o'tgansiz!")
            return

        self.bot.register_next_step_handler(message, self.ask_telegram_login)

    async def ask_telegram_login(self, message):
        self.telegram_login = message.text.strip()
        await self.bot.send_message(message.chat.id, "Telegram @user nomini kiriting")
        self.bot.register_next_step_handler(message, self.ask_telegram_username)

    async def ask_telegram_username(self, message):
        self.telegram_username = message.text.strip()
        await self.bot.send_message(message.chat.id, "Telegram ID raqamini kiriting")
        self.bot.register_next_step_handler(message, self.ask_telegram_id)

    async def ask_telegram_id(self, message):
        self.telegram_id = int(message.text.strip())
        await self.bot.send_message(message.chat.id, "Bookmacer saiti nomini kiriting!")
        self.bot.register_next_step_handler(message, self.ask_bookmaker_site)

    async def ask_bookmaker_site(self, message):
        self.bookmaker_site = message.text.strip()
        await self.bot.send_message(message.chat.id, "Bookmacer saytida ro'yxatdan o'tgan email manzilini kiriting")
        self.bot.register_next_step_handler(message, self.ask_email)

    async def ask_email(self, message):
        self.email = message.text.strip()
        await self.bot.send_message(message.chat.id, "Accountingiz loginini kiriting")
        self.bot.register_next_step_handler(message, self.ask_accounting_login)

    async def ask_accounting_login(self, message):
        self.accounting_login = message.text.strip()
        await self.bot.send_message(message.chat.id, "Accountingiz parolini kiriting")
        self.bot.register_next_step_handler(message, self.ask_accounting_password)

    async def ask_accounting_password(self, message):
        self.accounting_password = message.text.strip()
        await self.bot.send_message(message.chat.id, "Hisobingiz ID raqamini kiriting")
        self.bot.register_next_step_handler(message, self.ask_account_id)

    async def ask_account_id(self, message):
        self.account_id = message.text.strip()
        await self.bot.send_message(message.chat.id, "Accountingiz URL manzilini kiriting")
        self.bot.register_next_step_handler(message, self.ask_account_url)

    async def ask_account_url(self, message):
        self.account_url = message.text.strip()
        # Tasdiqlash tugmasi bilan xabar
        markup = self.bot.inline_keyboard_markup([["Tasdiqlash"]])
        await self.bot.send_message(message.chat.id, "Kiritilgan ma'lumotlar to'g'riligini tasdiqlang!", reply_markup=markup)

    async def confirm_registration(self, call):
        admin_data = {
            "telegram_login": self.telegram_login,
            "telegram_username": self.telegram_username,
            "telegram_id": self.telegram_id,
            "bookmaker_site": self.bookmaker_site,
            "email": self.email,
            "accounting_login": self.accounting_login,
            "accounting_password": self.accounting_password,
            "account_id": self.account_id,
            "account_url": self.account_url
        }
        save_admin_to_db(self.db, admin_data)
        await self.bot.edit_message_text(call.message.chat.id, call.message.message_id, "Ro'yxatdan o'tish yakunlandi")
