from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from aiogram.fsm.context import FSMContext

from states import GamePlan

async def start(message: Message, state: FSMContext):
    await state.clear()

    await message.answer(
        "Assalomu alaykum\n"
        "O'yin rejasini tuzamiz.\n\n"
        "Avval bugungi sanani yozing."
    )

    await state.set_state(GamePlan.date)

async def sana(message: Message, state: FSMContext):
    await state.update_data(date=message.text)

    await message.answer(
        "Qabul qilindi \n"
        "Endi o'yin boshlanish vaqtini yozing.\n"
        "Masalan: 18:00")

    await state.set_state(GamePlan.time)


async def vaqt(message: Message, state: FSMContext):
    await state.update_data(time=message.text)

    await message.answer(
        "O'yin turini yozing.\n"
        "Masalan: futbol, shaxmat, voleybol..."
    )

    await state.set_state(GamePlan.game_type)


async def oyin_turi(message: Message, state: FSMContext):
    await state.update_data(game_type=message.text)
    await message.answer(
        "O'yin joyini yozing.\n"
        'Masalan: "Sport zal", "Bog\'"')
    await state.set_state(GamePlan.place)


async def oyin_joyi(message: Message, state: FSMContext):
    await state.update_data(place=message.text)

    await message.answer(
        "Nechta ishtirokchi bo'ladi?\n"
        "Masalan: 10"
    )

    await state.set_state(GamePlan.participants)


async def ishtirokchilar(message: Message, state: FSMContext):
    await state.update_data(participants=message.text)

    await message.answer(
        "Jamoa nomini yozing.\n"
        'Masalan: "Yulduzlar"'
    )

    await state.set_state(GamePlan.team_name)


async def jamoa_nomi(message: Message, state: FSMContext):
    await state.update_data(team_name=message.text)

    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="Ha"),
                KeyboardButton(text="Yo'q")
            ]
        ],
        resize_keyboard=True
    )

    await message.answer(
        "Kirish bepulmi? ",
        reply_markup=keyboard)

    await state.set_state(GamePlan.paid)


async def kirish_bepul(message: Message, state: FSMContext):
    await state.update_data(paid=message.text)

    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="Choyxona"),
                KeyboardButton(text="Uyda")
            ]
        ],
        resize_keyboard=True
    )
    await message.answer(
        "O'yindan keyin qayerda atirfand bo'lasiz? ",
        reply_markup=keyboard)
    await state.set_state(GamePlan.after_place)


async def keyingi_joy(message: Message, state: FSMContext):
    await state.update_data(after_place=message.text)

    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text="Ha"),
                KeyboardButton(text="Yo'q")
            ]
        ],
        resize_keyboard=True)

    await message.answer("O'yinda musiqa bo'ladimi? ",
        reply_markup=keyboard)
    await state.set_state(GamePlan.music)


async def musiqa(message: Message, state: FSMContext):
    await state.update_data(music=message.text)

    await message.answer(
        "Qo'shimcha izoh yozing. \n"
        "Agar izoh bo'lmasa, '-' yozing.")
    await state.set_state(GamePlan.note)


async def izoh(message: Message, state: FSMContext):
    await state.update_data(note=message.text)
    data = await state.get_data()
    natija = (
        "O'YIN REJASI\n"
        "━━━━━━━━━━━━━━━━━━\n"
        f"Sana: {data['date']}\n"
        f"Vaqt: {data['time']}\n"
        f"O'yin turi: {data['game_type']}\n"
        f"Joy: {data['place']}\n"
        f"Ishtirokchilar: {data['participants']} ta\n"
        f"Jamoa: {data['team_name']}\n"
        f"Kirish bepulmi: {data['paid']}\n"
        f"O'yindan keyin: {data['after_place']}\n"
        f"Musiqa: {data['music']}\n"
        f"Izoh: {data['note']}\n"
        "━━━━━━━━━━━━━━━━━━")
    await message.answer(natija)
    await state.clear()