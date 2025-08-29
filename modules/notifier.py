import asyncio

class Notifier:
    def __init__(self, bot):
        self.bot = bot

    async def send_push(self, admin_id, text, duration=3):
        """
        Adminga qisqa vaqtli push xabari yuboradi.
        :param admin_id: Telegram ID
        :param text: Xabar matni
        :param duration: ko'rsatish vaqti sekundlarda
        """
        message = await self.bot.send_message(admin_id, text)
        await asyncio.sleep(duration)
        try:
            await self.bot.delete_message(admin_id, message.message_id)
        except:
            pass

    async def notify_round_end(self, admin_id, round_number):
        """
        Raund oxiriga yaqin xabar yuboradi.
        """
        text = f"{round_number} da o'yinni to'xtating!"
        await self.send_push(admin_id, text)

    async def notify_custom(self, admin_id, text):
        """
        Maxsus xabar yuborish.
        """
        await self.send_push(admin_id, text)
