import asyncio

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart



from funksiya_bot import *

dp = Dispatcher()
dp.message.register(start, CommandStart())

TOKEN = "8992598431:AAEZTIsMr6AVqFvKXVq9OWdVnukrOvBM68o"


bot = Bot(TOKEN)

dp.startup.register(CommandStart)



dp.message.register(sana, GamePlan.date)
dp.message.register(vaqt, GamePlan.time)
dp.message.register(oyin_turi, GamePlan.game_type)
dp.message.register(oyin_joyi, GamePlan.place)
dp.message.register(ishtirokchilar, GamePlan.participants)
dp.message.register(jamoa_nomi, GamePlan.team_name)
dp.message.register(kirish_bepul, GamePlan.paid)
dp.message.register(keyingi_joy, GamePlan.after_place)
dp.message.register(musiqa, GamePlan.music)
dp.message.register(izoh, GamePlan.note)


async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())