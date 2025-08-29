from utils import get_admin_by_telegram_id, delete_admin_from_db

class Cabinet:
    def __init__(self, bot, db):
        self.bot = bot
        self.db = db

    async def open_cabinet(self, message):
        admin_id = message.from_user.id
        admin_data = get_admin_by_telegram_id(self.db, admin_id)
        if not admin_data:
            await self.bot.send_message(admin_id, "Hisobingiz hali botning ro'yxatidan o'tmagan!")
            return

        markup = self.bot.inline_keyboard_markup([["Hisobni o'chirish", "Qaytish"]])
        await self.bot.send_message(admin_id, "Kabinet bo‘limi:", reply_markup=markup)

    async def delete_account(self, call):
        admin_id = call.from_user.id
        delete_admin_from_db(self.db, admin_id)
        await self.bot.edit_message_text(call.message.chat.id, call.message.message_id, "Hisobingiz o‘chirildi")
        # Qaytish tugmasi bilan start sahifaga qaytish
        markup = self.bot.inline_keyboard_markup([["Davom etish", "Kabinet"]])
        await self.bot.send_message(admin_id, "Bosh sahifa:", reply_markup=markup)

    async def go_back(self, call):
        admin_id = call.from_user.id
        markup = self.bot.inline_keyboard_markup([["Davom etish", "Kabinet"]])
        await self.bot.edit_message_text(call.message.chat.id, call.message.message_id, "Bosh sahifa:", reply_markup=markup)
