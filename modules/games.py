from utils import get_admin_by_telegram_id, save_game_url, send_push_notification

class Games:
    def __init__(self, bot, db):
        self.bot = bot
        self.db = db

    async def choose_game(self, message):
        admin_id = message.from_user.id
        admin_data = get_admin_by_telegram_id(self.db, admin_id)
        if not admin_data:
            await self.bot.send_message(admin_id, "Davom etish uchun avval ro'yxatdan o'ting!")
            return

        markup = self.bot.inline_keyboard_markup([["AVIATOR", "LUCKY JET"]])
        await self.bot.send_message(admin_id, "Casino o'yin turini tanlang!", reply_markup=markup)

    async def aviator_selected(self, call, url):
        admin_id = call.from_user.id
        success = save_game_url(self.db, admin_id, "Aviator", url)
        if success:
            await send_push_notification(self.bot, admin_id, "Bot casino saitiga muvaffaqiyatli bog'landi!✅️")
        else:
            await send_push_notification(self.bot, admin_id, "Bot casino saitiga bog'lanishida xatolik ro'y berdi!❌️")
        markup = self.bot.inline_keyboard_markup([["Boshlash", "Qaytish"]])
        await self.bot.send_message(admin_id, "O'yin boshqaruvi:", reply_markup=markup)

    async def luckyjet_selected(self, call, url):
        admin_id = call.from_user.id
        success = save_game_url(self.db, admin_id, "LuckyJet", url)
        if success:
            await send_push_notification(self.bot, admin_id, "Bot casino saitiga muvaffaqiyatli bog'landi!✅️")
        else:
            await send_push_notification(self.bot, admin_id, "Bot casino saitiga bog'lanishida xatolik ro'y berdi!❌️")
        markup = self.bot.inline_keyboard_markup([["Boshlash", "Qaytish"]])
        await self.bot.send_message(admin_id, "O'yin boshqaruvi:", reply_markup=markup)

    async def stop_game(self, call):
        admin_id = call.from_user.id
        markup = self.bot.inline_keyboard_markup([["Boshlash", "Qaytish"]])
        await self.bot.edit_message_text(call.message.chat.id, call.message.message_id, "O'yin to'xtatildi.", reply_markup=markup)
