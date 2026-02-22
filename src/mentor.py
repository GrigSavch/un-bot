import database
import datetime

from aiogram.filters.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, KeyboardButton

from utils import make_buttons

import utils

cp_fields = [
    "Email",
    "Телефон",
    "Университет",
    "Факультет",
    "Год окончания",
    "Резюме",
    "О себе",
    "Хобби",
    "Фото",
    "Доп. образование",
    "Работа",
    "Должность",
    "Основное направление",
    "Предпочтительная связь",
    "Специализация",
    "Рекомендации",
    "Почему решили стать ментором",
    "Кого хотите в качестве менти",
    "Чем готовы поделиться",
    "Сколько человек готовы взять",
    "Тип менторства",
]

cp_fields_name = [
    "email",
    "phone",
    "university",
    "faculty",
    "finish_year",
    "cv",
    "about",
    "hobby",
    "photo",
    "additional_education",
    "job",
    "post",
    "main_direction",
    "communicate_type",
    "specialization",
    "recommendations",
    "why_mentor",
    "who_mentee",
    "share_mentee",
    "how_many",
    "type",
]


def get_cp_buttons():
    return [
        [
            KeyboardButton(text=cp_fields[0]),
            KeyboardButton(text=cp_fields[1]),
            KeyboardButton(text=cp_fields[2]),
        ],
        [
            KeyboardButton(text=cp_fields[3]),
            KeyboardButton(text=cp_fields[4]),
            KeyboardButton(text=cp_fields[5]),
        ],
        [
            KeyboardButton(text=cp_fields[6]),
            KeyboardButton(text=cp_fields[7]),
            KeyboardButton(text=cp_fields[8]),
        ],
        [
            KeyboardButton(text=cp_fields[9]),
            KeyboardButton(text=cp_fields[10]),
            KeyboardButton(text=cp_fields[11]),
        ],
        [KeyboardButton(text=cp_fields[12]), KeyboardButton(text=cp_fields[13])],
        [KeyboardButton(text=cp_fields[14]), KeyboardButton(text=cp_fields[15])],
        [KeyboardButton(text=cp_fields[16])],
        [KeyboardButton(text=cp_fields[17])],
        [KeyboardButton(text=cp_fields[18])],
        [KeyboardButton(text=cp_fields[19])],
        [KeyboardButton(text=cp_fields[20])],
    ]


class Text:
    no_requests = "У вас пока нет заявок"

    no_events = "Событий пока нет"

    change_profile = "Какое поле хотите изменить?"


class Buttons:
    menu = [
        [KeyboardButton(text="Посмотреть заявки")],
        [KeyboardButton(text="Календарь активностей")],
        [
            KeyboardButton(text="Мой профиль"),
            KeyboardButton(text="Редактировать профиль"),
        ],
    ]

    check_requests = [
        [KeyboardButton(text="Принять")],
        [KeyboardButton(text="Отклонить")],
        [KeyboardButton(text="Предыдущая"), KeyboardButton(text="Следующая")],
    ]

    check_requests_status = [[KeyboardButton(text="Подтверждаю")]]

    change_profile = get_cp_buttons()

    main_directions = [
        [KeyboardButton(text="Наука")],
        [KeyboardButton(text="Бизнес/предпринимательство")],
        [KeyboardButton(text="Карьера")],
        [KeyboardButton(text="Жизненная навигация")],
    ]

    type = [[KeyboardButton(text="Индивидуальный")], [KeyboardButton(text="Групповой")]]


class MentorStates(StatesGroup):
    menu = State()

    check_requests = State()
    check_requests_status = State()

    change_profile = State()
    change_profile_choose = State()
    change_profile_confirm = State()


async def menu_handler(message: Message, state: FSMContext):
    user = await database.get_user_from_chat_id(message.chat.id)

    match message.text:
        case "Посмотреть заявки":
            with database.session() as session:
                requests = (
                    session.query(database.Request)
                    .filter(database.Request.mentor_id == user.id)
                    .all()
                )
                if len(requests) == 0:
                    await message.answer(
                        Text.no_requests, reply_markup=make_buttons(Buttons.menu)
                    )
                else:
                    await state.set_state(MentorStates.check_requests)
                    await state.update_data(check_requests=requests)
                    await state.update_data(check_requests_index=0)
                    await requests[0].show_in_mentor_chat(
                        message, make_buttons(Buttons.check_requests, True)
                    )
        case "Календарь активностей":
            with database.session() as session:
                events = (
                    session.query(database.ActiveCalendar)
                    .where(database.ActiveCalendar.date > datetime.datetime.now())
                    .order_by(database.ActiveCalendar.date)
                    .all()
                )
                if len(events) == 0:
                    await message.answer(
                        Text.no_events, reply_markup=make_buttons(Buttons.menu)
                    )
                else:
                    text = ""
                    for i in range(0, min(10, len(events))):
                        text += f"{events[i]}"
                    for i in range(
                        0, len(text) // 4096 + 1 if len(text) % 4096 != 0 else 0
                    ):
                        await message.answer(
                            text[i * 4096 : (i + 1) * 4096],
                            reply_markup=make_buttons(Buttons.menu),
                        )

        case "Мой профиль":
            user = await database.get_user_from_chat_id(message.chat.id)
            await message.answer("Ваш профиль")
            await user.show_in_chat(message, make_buttons(Buttons.menu), True)
        case "Редактировать профиль":
            await state.set_state(MentorStates.change_profile)
            await message.answer(
                Text.change_profile,
                reply_markup=make_buttons(Buttons.change_profile, True),
            )


async def check_requests_handler(message: Message, state: FSMContext):
    requests = await state.get_value("check_requests")
    index = await state.get_value("check_requests_index")

    if message.text == "Назад":
        await state.set_state(MentorStates.menu)
        await message.answer("Меню", reply_markup=make_buttons(Buttons.menu))

    elif message.text == "Предыдущая":
        if index == 0:
            await message.answer(
                "Это первая заявка",
                reply_markup=make_buttons(Buttons.check_requests, True),
            )
        else:
            new_index = index - 1
            await state.update_data(my_requests_index=new_index)
            await requests[new_index].show_in_mentor_chat(
                message, make_buttons(Buttons.check_requests, True)
            )

    elif message.text == "Следующая":
        if index == len(requests) - 1:
            await message.answer(
                "Заявок больше нет",
                reply_markup=make_buttons(Buttons.check_requests, True),
            )
        else:
            new_index = index + 1
            await state.update_data(my_requests_index=new_index)
            await requests[new_index].show_in_mentor_chat(
                message, make_buttons(Buttons.check_requests, True)
            )

    elif message.text == "Принять":
        await state.set_state(MentorStates.check_requests_status)
        await state.update_data(new_status="Принята")
        await message.answer(
            "Подтвердите принятие заявки",
            reply_markup=make_buttons(Buttons.check_requests_status, True),
        )

    elif message.text == "Отклонить":
        await state.set_state(MentorStates.check_requests_status)
        await state.update_data(new_status="Отклонена")
        await message.answer(
            "Подтвердите отклонение заявки",
            reply_markup=make_buttons(Buttons.check_requests_status, True),
        )

    else:
        await message.answer(
            "Попробуйте еще раз",
            reply_markup=make_buttons(Buttons.check_requests, True),
        )


async def check_requests_status_handler(message: Message, state: FSMContext, bot):
    requests = await state.get_value("check_requests")
    index = await state.get_value("check_requests_index")

    if message.text == "Назад":
        await state.set_state(MentorStates.check_requests)
        await requests[index].show_in_mentor_chat(
            message, make_buttons(Buttons.check_requests, True)
        )

    elif message.text == "Подтверждаю":
        new_status = await state.get_value("new_status")
        with database.session() as session:
            session.execute(
                database.update(database.Request)
                .where(database.Request.id == requests[index].id)
                .values(status=new_status)
            )
            session.commit()
        await requests[index].notify_mentee(bot)
        await state.clear()
        await state.set_state(MentorStates.menu)
        await message.answer("Меню", reply_markup=make_buttons(Buttons.menu))

    else:
        await message.answer(
            "Попробуйте еще раз",
            reply_markup=make_buttons(Buttons.check_requests_status, True),
        )


async def change_profile_handler(message: Message, state: FSMContext):
    if message.text == "Назад":
        await state.set_state(MentorStates.menu)
        await message.answer("Меню", reply_markup=make_buttons(Buttons.menu))

    elif message.text in cp_fields:
        await state.set_state(MentorStates.change_profile_choose)
        await state.update_data(field=message.text)

        if message.text == cp_fields[12]:
            await message.answer(
                f"Укажите новые данные: {message.text.lower()}",
                reply_markup=make_buttons(Buttons.main_directions, True),
            )
        elif message.text == cp_fields[20]:
            await message.answer(
                f"Укажите новые данные: {message.text.lower()}",
                reply_markup=make_buttons(Buttons.type, True),
            )
        else:
            await message.answer(
                f"Укажите новые данные: {message.text.lower()}",
                reply_markup=make_buttons(),
            )

    else:
        await message.answer(
            "Попробуйте еще раз",
            reply_markup=make_buttons(Buttons.change_profile, True),
        )


async def change_profile_choose_handler(message: Message, state: FSMContext):
    field = await state.get_value("field")

    if message.text == "Назад":
        await state.set_state(MentorStates.change_profile)
        await message.answer(
            Text.change_profile, reply_markup=make_buttons(Buttons.change_profile, True)
        )

    else:
        await state.update_data(new_field=message.text)
        if field == cp_fields[0]:  # Email
            if not utils.validate_email(message.text):
                await message.answer(
                    "Неверный формат. Попробуйте еще раз", reply_markup=make_buttons()
                )
                return

        elif field == cp_fields[1]:  # Телефон
            if not utils.validate_phone(message.text):
                await message.answer(
                    "Неверный формат. Попробуйте еще раз", reply_markup=make_buttons()
                )
                return

        elif field == cp_fields[4]:  # Год окончания
            if not utils.validate_finish_year(message.text):
                await message.answer(
                    "Неверный формат. Попробуйте еще раз", reply_markup=make_buttons()
                )
                return

        elif field == cp_fields[5]:  # Резюме
            if message.document is not None:
                await state.update_data(new_field=message.document.file_id)
            else:
                await state.update_data(new_field=message.text)

        elif field == cp_fields[8]:  # Фото
            if message.photo is not None:
                await state.update_data(new_field=message.photo[0].file_id)
            else:
                await message.answer(
                    "Вы отправили не фото. Попробуйте еще раз",
                    reply_markup=make_buttons(),
                )
                return

        elif field == cp_fields[12]:  # Основное направление
            if message.text not in [
                "Наука",
                "Бизнес/предпринимательство",
                "Карьера",
                "Жизненная навигация",
            ]:
                await message.answer(
                    "Попробуйте еще раз",
                    reply_markup=make_buttons(Buttons.main_directions, True),
                )
                return

        elif field == cp_fields[20]:  # Тип менторства
            if message.text not in ["Индивидуальный", "Групповой"]:
                await message.answer(
                    "Попробуйте еще раз", reply_markup=make_buttons(Buttons.type, True)
                )
                return

        await state.set_state(MentorStates.change_profile_confirm)
        if field == cp_fields[5]:
            await database.send_cv(message, await state.get_value("new_field"), None)
        elif field == cp_fields[8]:
            await message.answer_photo(message.photo[0].file_id, caption="Новое фото")
        else:
            await message.answer(f"Новые данные\n\n<b>{field}</b>: {message.text}")
        button = [[KeyboardButton(text="Отправить")]]
        await message.answer(
            "Подтвердите изменение данных", reply_markup=make_buttons(button, True)
        )


async def change_profile_confirm_handler(message: Message, state: FSMContext):
    field = await state.get_value("field")
    new_field = await state.get_value("new_field")

    if message.text == "Назад":
        await state.set_state(MentorStates.change_profile_choose)
        if field == cp_fields[12]:
            await message.answer(
                f"Укажите новые данные: {field.lower()}",
                reply_markup=make_buttons(Buttons.main_directions, True),
            )
        elif field == cp_fields[20]:
            await message.answer(
                f"Укажите новые данные: {field.lower()}",
                reply_markup=make_buttons(Buttons.type, True),
            )
        else:
            await message.answer(
                f"Укажите новые данные: {field.lower()}", reply_markup=make_buttons()
            )

    elif message.text == "Отправить":
        name = cp_fields_name[cp_fields.index(field)]
        update = {name: new_field}

        with database.session() as session:
            session.execute(
                database.update(database.Mentor)
                .where(database.Mentor.chat_id == message.chat.id)
                .values(**update)
            )
            session.commit()

        await state.clear()
        await state.set_state(MentorStates.menu)
        await message.answer(
            "Данные обновлены", reply_markup=make_buttons(Buttons.menu)
        )

    else:
        button = [[KeyboardButton(text="Отправить")]]
        await message.answer(
            "Попробуйте еще раз", reply_markup=make_buttons(button, True)
        )
