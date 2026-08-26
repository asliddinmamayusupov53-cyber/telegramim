from aiogram.fsm.state import State, StatesGroup


class GamePlan(StatesGroup):
    date = State()
    time = State()
    game_type = State()
    place = State()
    participants = State()
    team_name = State()
    paid = State()
    after_place = State()
    music = State()
    note = State()