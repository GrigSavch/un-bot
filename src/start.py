import database
from utils import make_buttons

import registration
import admin
import mentor
import mentee

from aiogram.filters.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, KeyboardButton


class States(StatesGroup):
    first_time = State()


async def command_start_handler(message: Message, state: FSMContext) -> None:
    user = await database.get_user_from_chat_id(message.chat.id)

    if user is None:
        await state.set_state(States.first_time)
        buttons = [[KeyboardButton(text="Да"), KeyboardButton(text="Нет")]]
        await message.answer(
            ("Добрый день! Это бот Физтех-Союза. Он поможет менторам" 
             "и менти найти друг друга!\n\nХотите начать?"),
            reply_markup=make_buttons(buttons),
        )
    elif not user.verified:
        await message.answer(
            ("Добрый день! Ваша заявка на регистрацию ожидает "
             "подтверждения, по готовности вам придет уведомление")
        )
    else:
        if isinstance(user, database.Admin):
            await state.set_state(admin.AdminStates.menu)
            await message.answer(
                "Меню", reply_markup=make_buttons(admin.Buttons.menu)
            )
        elif isinstance(user, database.Mentor):
            await state.set_state(mentor.MentorStates.menu)
            await message.answer(
                "Меню", reply_markup=make_buttons(mentor.Buttons.menu)
            )
        elif isinstance(user, database.Mentee):
            await state.set_state(mentee.MenteeStates.menu)
            await message.answer(
                "Меню", reply_markup=make_buttons(mentee.Buttons.menu)
            )


async def first_time_handler(message: Message, state: FSMContext) -> None:
    if message.text == "Да":
        await state.set_state(registration.States.role)
        buttons = [
            [KeyboardButton(text="Ментор")],
            [KeyboardButton(text="Менти")],
            [KeyboardButton(text="Админ")],
        ]
        await message.answer(
            "Выберите вашу роль", reply_markup=make_buttons(buttons)
        )
    elif message.text == "Нет":
        await state.clear()
        await message.answer("До встречи. Если передумали, нажмите /start")
    else:
        await state.set_state(States.first_time)
        buttons = [[KeyboardButton(text="Да"), KeyboardButton(text="Нет")]]
        await message.answer(
            (
                "Добрый день! Это бот Физтех-Союза. Он поможет менторам и"
                "менти найти друг друга!\n\nХотите начать?"
            ),
            reply_markup=make_buttons(buttons),
        )
