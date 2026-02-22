import datetime

from aiogram.filters.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram.types import KeyboardButton, Message

import database
import utils
from utils import make_buttons

cp_fields = [
    "Email",
    "Телефон",
    "Университет",
    "Факультет",
    "Год окончания",
    "Резюме",
    "О себе",
    "Хобби",
    "Опыт работы",
    "Участие в стажировках",
    "Почему решили участвовать",
    "Что хотите получить от программы",
    "Что для вас положительный результат",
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
    "job_experience",
    "internship",
    "why_participate",
    "what_find_out",
    "what_positive_result",
    "time_type",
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
        ],
        [KeyboardButton(text=cp_fields[11])],
        [KeyboardButton(text=cp_fields[12])],
        [KeyboardButton(text=cp_fields[13])],
    ]


class Text:
    no_requests = "У вас пока нет заявок"
    my_requests_delete = "Вы действительно хотите удалить заявку?"
    my_requests_delete_success = "Заявка удалена"

    make_request = "Выберите ментора, которому хотите отправить заявку"
    make_request_no_mentors = "Пока некому подать заявку"
    make_request_why_this_mentor = "Почему вы решили выбрать именно этого ментора"
    make_request_success = "Заявка успешно отправлена. Ментор получит уведомление"
    mentor_notify = "У вас новая заявка"

    @staticmethod
    def make_request_confirm(mentor):
        return (
            f"Отправить заявку ментору {mentor.name} {mentor.surname}?\n"
            f"Ментор получит доступ к вашей анкете"
        )

    @staticmethod
    def make_request_confirm_error(mentor):
        return f"Попробуйте еще раз. {Text.make_request_confirm(mentor)}\n"

    no_mentors = "Менторов пока нет"
    mentor_list = "Выберите ментора, чтобы отобразить его анкету"
    mentor_list_error = f"Попробуйте еще раз. {mentor_list}"
    mentor_direction = "Выберите направление"
    mentor_direction_error = f"Попробуйте еще раз. {mentor_direction}"
    no_mentors_direction = "Менторов с этого направления пока нет"

    no_events = "Событий пока нет"

    change_profile = "Какое поле хотите изменить?"


class Buttons:
    menu = [
        [KeyboardButton(text="Мои заявки")],
        [KeyboardButton(text="Создать заявку")],
        [KeyboardButton(text="Список всех менторов")],
        [KeyboardButton(text="Менторы по направлениям")],
        [KeyboardButton(text="Календарь активностей")],
        [
            KeyboardButton(text="Мой профиль"),
            KeyboardButton(text="Редактировать профиль"),
        ],
    ]

    mentor_list = [
        [KeyboardButton(text="Предыдущая"), KeyboardButton(text="Следующая")]
    ]
    mentor_direction = [
        [KeyboardButton(text="Наука")],
        [KeyboardButton(text="Бизнес/предпринимательство")],
        [KeyboardButton(text="Карьера")],
        [KeyboardButton(text="Жизненная навигация")],
    ]

    my_requests = [
        [KeyboardButton(text="Предыдущая"), KeyboardButton(text="Следующая")],
        [KeyboardButton(text="Удалить")],
    ]

    my_requests_delete = [[KeyboardButton(text="Удалить")]]

    change_profile = get_cp_buttons()

    time_type = [
        [KeyboardButton(text="Разовая консультация")],
        [KeyboardButton(text="Постоянное менторство")],
    ]


class MenteeStates(StatesGroup):
    menu = State()

    my_requests = State()
    my_requests_index = State()
    my_requests_delete = State()

    make_request = State()
    make_request_why_this_mentor = State()
    make_request_confirm = State()

    mentor_list = State()
    mentor_index = State()
    mentor_direction = State()

    active_calendar = State()

    change_profile = State()
    change_profile_choose = State()
    change_profile_confirm = State()


def get_buttons(mentors, index):
    def get_text(mentor):
        return f"{mentor.name} {mentor.surname}"

    buttons = utils.get_buttons(
        mentors[index * 8 : min((index + 1) * 8, len(mentors))], get_text
    )
    buttons.append(
        [KeyboardButton(text="Предыдущая"), KeyboardButton(text="Следующая")]
    )

    return buttons


async def menu_handler(message: Message, state: FSMContext) -> None:
    user = await database.get_user_from_chat_id(message.chat.id)

    match message.text:
        case "Мои заявки":
            with database.session() as session:
                requests = (
                    session.query(database.Request)
                    .filter(database.Request.mentee_id == user.id)
                    .all()
                )
                if len(requests) == 0:
                    await message.answer(
                        Text.no_requests,
                        reply_markup=make_buttons(Buttons.menu),
                    )
                else:
                    await state.set_state(MenteeStates.my_requests)
                    await state.update_data(my_requests=requests)
                    await state.update_data(my_requests_index=0)
                    await requests[0].show_in_mentee_chat(
                        message, make_buttons(Buttons.my_requests, True)
                    )
        case "Создать заявку":
            with database.session() as session:
                mentors = (
                    session.query(database.Mentor)
                    .filter(database.Mentor.verified)
                    .all()
                )
                if len(mentors) == 0:
                    await message.answer(
                        Text.make_request_no_mentors,
                        reply_markup=make_buttons(Buttons.menu),
                    )
                else:
                    mentors.sort(key=lambda u: f"{u.surname} {u.name}")
                    await state.set_state(MenteeStates.make_request)
                    await state.update_data(mentor_list=mentors)
                    await state.update_data(mentor_index=0)
                    await message.answer(
                        Text.make_request,
                        reply_markup=make_buttons(get_buttons(mentors, 0), True),
                    )
        case "Список всех менторов":
            with database.session() as session:
                mentors = (
                    session.query(database.Mentor)
                    .filter(database.Mentor.verified)
                    .all()
                )
                if len(mentors) == 0:
                    await message.answer(
                        Text.no_mentors,
                        reply_markup=make_buttons(Buttons.menu),
                    )
                else:
                    mentors.sort(key=lambda u: f"{u.surname} {u.name}")
                    await state.set_state(MenteeStates.mentor_list)
                    await state.update_data(mentor_list=mentors)
                    await state.update_data(mentor_index=0)
                    await message.answer(
                        Text.mentor_list,
                        reply_markup=make_buttons(get_buttons(mentors, 0), True),
                    )
        case "Менторы по направлениям":
            await state.set_state(MenteeStates.mentor_direction)
            await message.answer(
                Text.mentor_direction,
                reply_markup=make_buttons(Buttons.mentor_direction, True),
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
                    text = "Вот 10 ближайших событий:\n\n"
                    for i in range(0, min(10, len(events))):
                        text += f"{events[i]}"
                    for i in range(
                        0,
                        len(text) // 4096 + 1 if len(text) % 4096 != 0 else 0,
                    ):
                        await message.answer(
                            text[i * 4096 : (i + 1) * 4096],
                            reply_markup=make_buttons(Buttons.menu),
                        )
        case "Мой профиль":
            user = await database.get_user_from_chat_id(message.chat.id)
            await message.answer("Ваш профиль")
            await user.show_in_chat(message, make_buttons(Buttons.menu))
        case "Редактировать профиль":
            await state.set_state(MenteeStates.change_profile)
            await message.answer(
                Text.change_profile,
                reply_markup=make_buttons(Buttons.change_profile, True),
            )


async def my_requests_handler(message: Message, state: FSMContext) -> None:
    requests = await state.get_value("my_requests")
    index = await state.get_value("my_requests_index")

    if message.text == "Назад":
        await state.set_state(MenteeStates.menu)
        await message.answer("Меню", reply_markup=make_buttons(Buttons.menu))

    elif message.text == "Предыдущая":
        if index == 0:
            await message.answer(
                "Это первая заявка",
                reply_markup=make_buttons(Buttons.my_requests, True),
            )
        else:
            new_index = index - 1
            await state.update_data(my_requests_index=new_index)
            await requests[new_index].show_in_mentee_chat(
                message, make_buttons(Buttons.my_requests, True)
            )

    elif message.text == "Следующая":
        if index == len(requests) - 1:
            await message.answer(
                "Заявок больше нет",
                reply_markup=make_buttons(Buttons.my_requests, True),
            )
        else:
            new_index = index + 1
            await state.update_data(my_requests_index=new_index)
            await requests[new_index].show_in_mentee_chat(
                message, make_buttons(Buttons.my_requests, True)
            )

    elif message.text == "Удалить":
        await state.set_state(MenteeStates.my_requests_delete)
        await message.answer(
            Text.my_requests_delete,
            reply_markup=make_buttons(Buttons.my_requests_delete, True),
        )

    else:
        await message.answer(
            "Попробуйте еще раз",
            reply_markup=make_buttons(Buttons.my_requests, True),
        )


async def my_requests_delete_handler(message: Message, state: FSMContext) -> None:
    requests = await state.get_value("my_requests")
    index = await state.get_value("my_requests_index")

    if message.text == "Назад":
        await state.set_state(MenteeStates.my_requests)
        await requests[index].show_mentee_in_chat(
            message, make_buttons(Buttons.my_requests, True)
        )

    elif message.text == "Удалить":
        await state.clear()
        await state.set_state(MenteeStates.menu)
        with database.session() as session:
            session.execute(
                database.delete(database.Request).where(
                    database.Request.id == requests[index].id
                )
            )
            session.commit()
        await message.answer(
            Text.my_requests_delete_success,
            reply_markup=make_buttons(Buttons.menu),
        )
    else:
        await message.answer(
            "Попробуйте еще раз",
            reply_markup=make_buttons(Buttons.my_requests_delete, True),
        )


async def make_request_handler(message: Message, state: FSMContext) -> None:
    mentors = await state.get_value("mentor_list")
    index = await state.get_value("mentor_index")

    if message.text == "Назад":
        await state.set_state(MenteeStates.menu)
        await message.answer("Меню", reply_markup=make_buttons(Buttons.menu))

    elif message.text == "Предыдущая":
        if index == 0:
            await message.answer(
                "Это первая страница",
                reply_markup=make_buttons(get_buttons(mentors, index), True),
            )
        else:
            new_index = index - 1
            await state.update_data(mentor_index=new_index)
            await message.answer(
                Text.make_request,
                reply_markup=make_buttons(get_buttons(mentors, new_index), True),
            )

    elif message.text == "Следующая":
        if index == (len(mentors) // 8 - 1 if len(mentors) % 8 == 0 else 0):
            await message.answer(
                "Это последняя страница",
                reply_markup=make_buttons(get_buttons(mentors, index), True),
            )
        else:
            new_index = index + 1
            await state.update_data(mentor_index=new_index)
            await message.answer(
                Text.make_request,
                reply_markup=make_buttons(get_buttons(mentors, new_index), True),
            )

    else:
        mentor = None

        for i in range(index * 8, min((index + 1) * 8, len(mentors))):
            info = message.text.strip().split()
            if (
                len(info) == 2
                and mentors[i].name == info[0]
                and mentors[i].surname == info[1]
            ):
                mentor = mentors[i]
                break

        if mentor is None:
            await message.answer(
                Text.mentor_list_error,
                reply_markup=make_buttons(get_buttons(mentors, index), True),
            )

        else:
            await state.set_state(MenteeStates.make_request_why_this_mentor)
            await state.update_data(mentor=mentor)
            await message.answer(
                Text.make_request_why_this_mentor, reply_markup=make_buttons()
            )


async def make_request_why_this_mentor_handler(
    message: Message, state: FSMContext
) -> None:
    mentors = await state.get_value("mentor_list")
    mentor = await state.get_value("mentor")
    index = await state.get_value("mentor_index")

    if message.text == "Назад":
        await state.set_state(MenteeStates.make_request)
        await message.answer(
            Text.make_request,
            reply_markup=make_buttons(get_buttons(mentors, index), True),
        )

    else:
        await state.set_state(MenteeStates.make_request_confirm)
        await state.update_data(reason=message.text)
        buttons = [[KeyboardButton(text="Отправить")]]
        await message.answer(
            Text.make_request_confirm(mentor),
            reply_markup=make_buttons(buttons, True),
        )


async def make_request_confirm_handler(
    message: Message, state: FSMContext, bot
) -> None:
    mentor = await state.get_value("mentor")
    user = await database.get_user_from_chat_id(message.chat.id)
    reason = await state.get_value("reason")

    if message.text == "Назад":
        await state.set_state(MenteeStates.make_request_why_this_mentor)
        await message.answer(
            Text.make_request_why_this_mentor, reply_markup=make_buttons()
        )

    elif message.text == "Отправить":
        with database.session() as session:
            session.add(
                database.Request(
                    mentor_id=mentor.id,
                    mentee_id=user.id,
                    why_this_mentor=reason,
                )
            )
            session.commit()
        await bot.send_message(mentor.chat_id, text=Text.mentor_notify)
        await state.clear()
        await state.set_state(MenteeStates.menu)
        await message.answer(
            Text.make_request_success, reply_markup=make_buttons(Buttons.menu)
        )

    else:
        buttons = [[KeyboardButton(text="Отправить")]]
        await message.answer(
            Text.make_request_confirm_error(mentor),
            reply_markup=make_buttons(buttons, True),
        )


async def mentor_list_handler(message: Message, state: FSMContext) -> None:
    mentors = await state.get_value("mentor_list")
    index = await state.get_value("mentor_index")

    if message.text == "Назад":
        await state.set_state(MenteeStates.menu)
        await message.answer("Меню", reply_markup=make_buttons(Buttons.menu))

    elif message.text == "Предыдущая":
        if index == 0:
            await message.answer(
                "Это первая страница",
                reply_markup=make_buttons(get_buttons(mentors, index), True),
            )
        else:
            new_index = index - 1
            await state.update_data(mentor_index=new_index)
            await message.answer(
                Text.mentor_list,
                reply_markup=make_buttons(get_buttons(mentors, new_index), True),
            )

    elif message.text == "Следующая":
        if index == (len(mentors) // 8 - 1 if len(mentors) % 8 == 0 else 0):
            await message.answer(
                "Это последняя страница",
                reply_markup=make_buttons(get_buttons(mentors, index), True),
            )
        else:
            new_index = index + 1
            await state.update_data(mentor_index=new_index)
            await message.answer(
                Text.mentor_list,
                reply_markup=make_buttons(get_buttons(mentors, new_index), True),
            )

    else:
        mentor = None

        for i in range(index * 8, min((index + 1) * 8, len(mentors))):
            info = message.text.strip().split()
            if (
                len(info) == 2
                and mentors[i].name == info[0]
                and mentors[i].surname == info[1]
            ):
                mentor = mentors[i]
                break

        if mentor is None:
            await message.answer(
                Text.mentor_list_error,
                reply_markup=make_buttons(get_buttons(mentors, index), True),
            )

        else:
            await mentor.show_in_chat(
                message, make_buttons(get_buttons(mentors, index), True)
            )


async def mentor_direction_handler(message: Message, state: FSMContext) -> None:
    if message.text == "Назад":
        await state.set_state(MenteeStates.menu)
        await message.answer("Меню", reply_markup=make_buttons(Buttons.menu))

    elif message.text in [
        "Наука",
        "Бизнес/предпринимательство",
        "Карьера",
        "Жизненная навигация",
    ]:
        with database.session() as session:
            mentors = (
                session.query(database.Mentor)
                .filter(
                    database.Mentor.verified
                    and database.Mentor.main_direction == message.text
                )
                .all()
            )
            if len(mentors) == 0:
                await state.set_state(MenteeStates.menu)
                await message.answer(
                    Text.no_mentors_direction,
                    reply_markup=make_buttons(Buttons.menu),
                )
            else:
                mentors.sort(key=lambda u: f"{u.surname} {u.name}")
                await state.set_state(MenteeStates.mentor_list)
                await state.update_data(mentor_list=mentors)
                await state.update_data(mentor_index=0)
                await message.answer(
                    Text.mentor_list,
                    reply_markup=make_buttons(get_buttons(mentors, 0), True),
                )

    else:
        await message.answer(
            Text.mentor_direction_error,
            reply_markup=make_buttons(Buttons.mentor_direction, True),
        )


async def change_profile_handler(message: Message, state: FSMContext):
    if message.text == "Назад":
        await state.set_state(MenteeStates.menu)
        await message.answer("Меню", reply_markup=make_buttons(Buttons.menu))

    elif message.text in cp_fields:
        await state.set_state(MenteeStates.change_profile_choose)
        await state.update_data(field=message.text)

        if message.text == cp_fields[13]:
            await message.answer(
                f"Укажите новые данные: {message.text.lower()}",
                reply_markup=make_buttons(Buttons.time_type, True),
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
        await state.set_state(MenteeStates.change_profile)
        await message.answer(
            Text.change_profile,
            reply_markup=make_buttons(Buttons.change_profile, True),
        )

    else:
        await state.update_data(new_field=message.text)
        if field == cp_fields[0]:  # Email
            if not utils.validate_email(message.text):
                await message.answer(
                    "Неверный формат. Попробуйте еще раз",
                    reply_markup=make_buttons(),
                )
                return

        elif field == cp_fields[1]:  # Телефон
            if not utils.validate_phone(message.text):
                await message.answer(
                    "Неверный формат. Попробуйте еще раз",
                    reply_markup=make_buttons(),
                )
                return

        elif field == cp_fields[4]:  # Год окончания
            if not utils.validate_finish_year(message.text):
                await message.answer(
                    "Неверный формат. Попробуйте еще раз",
                    reply_markup=make_buttons(),
                )
                return

        elif field == cp_fields[5]:  # Резюме
            if message.document is not None:
                await state.update_data(new_field=message.document.file_id)
            else:
                await state.update_data(new_field=message.text)

        elif field == cp_fields[13]:  # Тип менторства
            if message.text not in [
                "Разовая консультация",
                "Постоянное менторство",
            ]:
                await message.answer(
                    "Попробуйте еще раз",
                    reply_markup=make_buttons(Buttons.time_type, True),
                )
                return

        await state.set_state(MenteeStates.change_profile_confirm)
        if field == cp_fields[5]:
            await database.send_cv(message, await state.get_value("new_field"), None)
        else:
            await message.answer(f"Новые данные\n\n<b>{field}</b>: {message.text}")
        button = [[KeyboardButton(text="Отправить")]]
        await message.answer(
            "Подтвердите изменение данных",
            reply_markup=make_buttons(button, True),
        )


async def change_profile_confirm_handler(message: Message, state: FSMContext):
    field = await state.get_value("field")
    new_field = await state.get_value("new_field")

    if message.text == "Назад":
        await state.set_state(MenteeStates.change_profile_choose)
        if field == cp_fields[13]:
            await message.answer(
                f"Укажите новые данные: {field.lower()}",
                reply_markup=make_buttons(Buttons.time_type, True),
            )
        else:
            await message.answer(
                f"Укажите новые данные: {field.lower()}",
                reply_markup=make_buttons(),
            )

    elif message.text == "Отправить":
        name = cp_fields_name[cp_fields.index(field)]
        update = {name: new_field}

        with database.session() as session:
            session.execute(
                database.update(database.Mentee)
                .where(database.Mentee.chat_id == message.chat.id)
                .values(**update)
            )
            session.commit()

        await state.clear()
        await state.set_state(MenteeStates.menu)
        await message.answer(
            "Данные обновлены", reply_markup=make_buttons(Buttons.menu)
        )

    else:
        button = [[KeyboardButton(text="Отправить")]]
        await message.answer(
            "Попробуйте еще раз", reply_markup=make_buttons(button, True)
        )
