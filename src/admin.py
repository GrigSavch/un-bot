import database
import utils

from datetime import datetime
from aiogram.filters.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, KeyboardButton
from utils import make_buttons


class Text:
    no_requests = "Заявок нет"

    request_confirm = "Ваша заявка подтверждена. Нажмите /start"
    request_reject = (
        "К сожалению, ваша заявка была отклонена. "
        "Возможно вы указали неверные данные. "
        "Чтобы попробовать еще раз нажмите /start"
    )
    request_status = "Пользователю отправлено уведомление о статусе заявки"

    no_mentoring_requests = "Заявок на менторство нет"
    mentoring_requests = "Выберите заявку"

    @staticmethod
    def mailing(role):
        return f"Введите текст который получит каждый {role.lower()}"

    @staticmethod
    def mailing_confirm(role, text):
        return f"Каждый {role.lower()} получит следующий текст:\n\n{text}"

    mailing_finish = "Рассылка завершена"

    active_points_user = "Выберите пользователя кому начислить баллы"
    active_points_no_user = "Нет пользователей, кому можно начислить баллы"
    active_points_error = f"Попробуйте еще раз. {active_points_user}"
    active_points_amount = "Сколько баллов начислить пользователю"
    active_points_amount_error = f"Попробуйте еще раз. {active_points_amount}"
    active_points_confirm = "Баллы начислены"

    @staticmethod
    def active_points_print(user, points):
        role = ""
        if isinstance(user, database.Mentor):
            role = "Ментор"
        elif isinstance(user, database.Mentee):
            role = "Менти"

        return f"{role} {user.name} {user.surname} получит {points} баллов"

    no_events = "Событий пока нет"
    active_calendar = "Выберите действие с календарем"
    active_calendar_error = f"Попробуйте еще раз. {active_calendar}"
    active_calendar_add_datetime = (
        "Укажите дату и время события в формате DD.MM.YYYY HH:MM"
    )
    active_calendar_add_datetime_error = (
        f"Попробуйте еще раз. {active_calendar_add_datetime}"
    )
    active_calendar_add_past_error = (
        f"События в прошлом невозможны. {active_calendar_add_datetime_error}"
    )
    active_calendar_add_title = "Добавьте название события"
    active_calendar_add_description = "Добавьте описание события"

    @staticmethod
    def active_calendar_add_confirm(date, title, description):
        return (
            f"Добавить следующее событие в календарь?\n\n"
            f"<b>{date}</b>\n<i>{title}</i>\n{description}\n\n"
        )

    active_calendar_add_confirm_error = (
        f"Попробуйте еще раз. {active_calendar_add_confirm}"
    )
    active_calendar_add_success = "Событие добавлено"
    active_calendar_delete = "Напиши номер события, которое хотите удалить"
    active_calendar_delete_error = f"Попробуйте еще раз. {active_calendar_delete}"
    active_calendar_delete_confirm = "Удалить событие из календаря?"
    active_calendar_delete_confirm_error = "Удалить событие из календаря?"
    active_calendar_delete_success = "Событие удалено"


class Buttons:
    menu = [
        [KeyboardButton(text="Заявки на регистрацию")],
        [KeyboardButton(text="Заявки на менторство")],
        [KeyboardButton(text="Календарь активностей")],
        [
            KeyboardButton(text="Рассылка менторам"),
            KeyboardButton(text="Рассылка менти"),
        ],
        [KeyboardButton(text="Начисление баллов активности")],
        [KeyboardButton(text="Мой профиль")],
    ]

    registration_requests = [
        [KeyboardButton(text="Принять"), KeyboardButton(text="Отклонить")],
        [KeyboardButton(text="Предыдущая"), KeyboardButton(text="Следующая")],
    ]

    mentoring_requests = [
        [KeyboardButton(text="Предыдущая"), KeyboardButton(text="Следующая")]
    ]

    active_calendar = [
        [KeyboardButton(text="Посмотреть календарь")],
        [
            KeyboardButton(text="Добавить событие"),
            KeyboardButton(text="Удалить событие"),
        ],
    ]

    active_calendar_add_confirm = [[KeyboardButton(text="Добавить")]]
    active_calendar_delete_confirm = [[KeyboardButton(text="Удалить")]]


class AdminStates(StatesGroup):
    menu = State()

    registration_requests = State()
    request_index = State()

    mentoring_requests = State()
    mentoring_request_index = State()

    active_calendar = State()

    mailing = State()
    mailing_role = State()
    mailing_confirm = State()

    active_points = State()
    active_points_users = State()
    active_points_confirm = State()

    active_calendar_add_datetime = State()
    active_calendar_add_title = State()
    active_calendar_add_description = State()
    active_calendar_add_confirm = State()
    active_calendar_delete = State()
    active_calendar_delete_confirm = State()


def get_buttons(users, index):
    def get_text(user):
        role = ""
        if isinstance(user, database.Mentor):
            role = "Ментор"
        elif isinstance(user, database.Mentee):
            role = "Менти"

        return f"{role}: {user.name} {user.surname} ({user.points})"

    buttons = utils.get_buttons(
        users[index * 8 : min((index + 1) * 8, len(users))], get_text
    )
    buttons.append(
        [KeyboardButton(text="Предыдущая"), KeyboardButton(text="Следующая")]
    )

    return buttons


def get_mr_buttons(mentoring_requests, index):
    def get_text(request):
        with database.session() as session:
            request, mentor, mentee = (
                session.query(database.Request, database.Mentor, database.Mentee)
                .join(database.Mentor, database.Request.mentor_id == database.Mentor.id)
                .join(database.Mentee, database.Request.mentee_id == database.Mentee.id)
                .filter(database.Request.id == request.id)
                .one()
            )

            return (
                f"От {mentee.surname} {mentee.name[0]}. "
                f"к {mentor.surname} {mentor.name[0]}. ({request.id})"
            )

    buttons = utils.get_buttons(
        mentoring_requests[index * 8 : min((index + 1) * 8, len(mentoring_requests))],
        get_text,
    )
    buttons.append(
        [KeyboardButton(text="Предыдущая"), KeyboardButton(text="Следующая")]
    )

    return buttons


async def menu_handler(message: Message, state: FSMContext) -> None:
    match message.text:
        case "Заявки на регистрацию":
            with database.session() as session:
                requests = []
                for admin in (
                    session.query(database.Admin)
                    .filter(database.Admin.verified == False)
                    .all()
                ):
                    requests.append(admin)
                for mentor in (
                    session.query(database.Mentor)
                    .filter(database.Mentor.verified == False)
                    .all()
                ):
                    requests.append(mentor)
                for mentee in (
                    session.query(database.Mentee)
                    .filter(database.Mentee.verified == False)
                    .all()
                ):
                    requests.append(mentee)
                if len(requests) == 0:
                    await message.answer(
                        Text.no_requests, reply_markup=make_buttons(Buttons.menu)
                    )
                else:
                    await state.set_state(AdminStates.registration_requests)
                    await state.update_data(registration_requests=requests)
                    await state.update_data(request_index=0)
                    await requests[0].show_in_chat(
                        message, make_buttons(Buttons.registration_requests, True), True
                    )

        case "Заявки на менторство":
            with database.session() as session:
                requests = []
                for request in session.query(database.Request).all():
                    requests.append(request)
                if len(requests) == 0:
                    await message.answer(
                        Text.no_mentoring_requests,
                        reply_markup=make_buttons(Buttons.menu),
                    )
                else:
                    requests.sort(key=lambda r: {r.created_ts})
                    await state.set_state(AdminStates.mentoring_requests)
                    await state.update_data(mentoring_requests=requests)
                    await state.update_data(mentoring_request_index=0)
                    await message.answer(
                        Text.mentoring_requests,
                        reply_markup=make_buttons(get_mr_buttons(requests, 0), True),
                    )

        case "Календарь активностей":
            await state.set_state(AdminStates.active_calendar)
            await message.answer(
                Text.active_calendar,
                reply_markup=make_buttons(Buttons.active_calendar, True),
            )

        case "Рассылка менторам":
            await state.set_state(AdminStates.mailing)
            await state.update_data(mailing_role="Ментор")
            await message.answer(Text.mailing("Ментор"), reply_markup=make_buttons())

        case "Рассылка менти":
            await state.set_state(AdminStates.mailing)
            await state.update_data(mailing_role="Менти")
            await message.answer(Text.mailing("Менти"), reply_markup=make_buttons())

        case "Начисление баллов активности":
            users = []
            with database.session() as session:
                for mentor in (
                    session.query(database.Mentor)
                    .filter(database.Mentor.verified)
                    .all()
                ):
                    users.append(mentor)
                for mentee in (
                    session.query(database.Mentee)
                    .filter(database.Mentee.verified)
                    .all()
                ):
                    users.append(mentee)
            if len(users) == 0:
                await message.answer(
                    Text.active_points_no_user, reply_markup=make_buttons(Buttons.menu)
                )
            else:
                users.sort(key=lambda u: f"{u.surname} {u.name}")
                await state.set_state(AdminStates.active_points)
                await state.update_data(active_points_users=users)
                await state.update_data(active_points_index=0)
                await message.answer(
                    Text.active_points_user,
                    reply_markup=make_buttons(get_buttons(users, 0), True),
                )

        case "Мой профиль":
            user = await database.get_user_from_chat_id(message.chat.id)
            await message.answer("Ваш профиль")
            await user.show_in_chat(message, make_buttons(Buttons.menu), True)


async def registration_requests_handler(
    message: Message, state: FSMContext, bot
) -> None:
    if message.text == "Назад":
        await state.set_state(AdminStates.menu)
        await message.answer("Меню", reply_markup=make_buttons(Buttons.menu))

    elif message.text in ["Принять", "Отклонить", "Предыдущая", "Следующая"]:
        index = await state.get_value("request_index")
        requests = await state.get_value("registration_requests")

        if message.text == "Принять":
            requests[index].verified = True
            requests[index].status = "Принята"

            with database.session() as session:
                if isinstance(requests[index], database.Admin):
                    session.execute(
                        database.update(database.Admin)
                        .where(database.Admin.id == requests[index].id)
                        .values(verified=True, status="Принята")
                    )
                    session.commit()
                elif isinstance(requests[index], database.Mentor):
                    session.execute(
                        database.update(database.Mentor)
                        .where(database.Mentor.id == requests[index].id)
                        .values(verified=True, status="Принята")
                    )
                    session.commit()
                elif isinstance(requests[index], database.Mentee):
                    session.execute(
                        database.update(database.Mentee)
                        .where(database.Mentee.id == requests[index].id)
                        .values(verified=True, status="Принята")
                    )
                    session.commit()

            await bot.send_message(requests[index].chat_id, text=Text.request_confirm)
            await message.answer(
                Text.request_status,
                reply_markup=make_buttons(Buttons.registration_requests, True),
            )

        elif message.text == "Отклонить":
            requests[index].status = "Отклонена"

            with database.session() as session:
                if isinstance(requests[index], database.Admin):
                    session.execute(
                        database.delete(database.Admin).where(
                            database.Admin.id == requests[index].id
                        )
                    )
                    session.commit()
                if isinstance(requests[index], database.Mentor):
                    session.execute(
                        database.delete(database.Mentor).where(
                            database.Mentor.id == requests[index].id
                        )
                    )
                    session.commit()
                if isinstance(requests[index], database.Mentee):
                    session.execute(
                        database.delete(database.Mentee).where(
                            database.Mentee.id == requests[index].id
                        )
                    )
                    session.commit()

            await bot.send_message(requests[index].chat_id, text=Text.request_reject)
            await message.answer(
                Text.request_status,
                reply_markup=make_buttons(Buttons.registration_requests, True),
            )

        elif message.text == "Предыдущая":
            if index == 0:
                await message.answer(
                    "Это первая заявка",
                    reply_markup=make_buttons(Buttons.registration_requests, True),
                )
            else:
                new_index = index - 1
                await state.update_data(request_index=new_index)
                await requests[new_index].show_in_chat(
                    message, make_buttons(Buttons.registration_requests, True), True
                )

        elif message.text == "Следующая":
            if index == len(requests) - 1:
                await message.answer(
                    "Заявок больше нет",
                    reply_markup=make_buttons(Buttons.registration_requests, True),
                )
            else:
                new_index = index + 1
                await state.update_data(request_index=new_index)
                await requests[new_index].show_in_chat(
                    message, make_buttons(Buttons.registration_requests, True), True
                )

    else:
        await message.answer(
            "Попробуйте еще раз",
            reply_markup=make_buttons(Buttons.registration_requests, True),
        )


async def mentoring_requests_handler(message: Message, state: FSMContext) -> None:
    index = await state.get_value("mentoring_request_index")
    requests = await state.get_value("mentoring_requests")

    if message.text == "Назад":
        await state.set_state(AdminStates.menu)
        await message.answer("Меню", reply_markup=make_buttons(Buttons.menu))

    elif message.text in ["Предыдущая", "Следующая"]:
        if message.text == "Предыдущая":
            if index == 0:
                await message.answer(
                    "Это первая страница",
                    reply_markup=make_buttons(get_mr_buttons(requests, index), True),
                )
            else:
                new_index = index - 1
                await state.update_data(mentoring_request_index=new_index)
                await message.answer(
                    Text.mentoring_requests,
                    reply_markup=make_buttons(
                        get_mr_buttons(requests, new_index), True
                    ),
                )

        elif message.text == "Следующая":
            if index == len(requests) // 8 + 0 if len(requests) % 8 != 0 else -1:
                await message.answer(
                    "Это последняя страница",
                    reply_markup=make_buttons(get_mr_buttons(requests, index), True),
                )
            else:
                new_index = index + 1
                await state.update_data(mentoring_request_index=new_index)
                await message.answer(
                    Text.mentoring_requests,
                    reply_markup=make_buttons(
                        get_mr_buttons(requests, new_index), True
                    ),
                )

    else:
        try:
            request_id = message.text.strip().split()[-1][1:-1]
            int(request_id)
        except Exception:
            await message.answer(
                "Попробуйте еще раз",
                reply_markup=make_buttons(get_mr_buttons(requests, index), True),
            )
            return

        request = None
        request_id = int(message.text.strip().split()[-1][1:-1])

        for i in range(index * 8, min((index + 1) * 8, len(requests))):
            if request_id == requests[i].id:
                request = requests[i]
                break

        if request is None:
            await message.answer(
                "Попробуйте еще раз",
                reply_markup=make_buttons(get_mr_buttons(requests, index), True),
            )

        else:
            await request.show_in_admin_chat(
                message, make_buttons(get_mr_buttons(requests, index), True)
            )


async def active_calendar_handler(message: Message, state: FSMContext) -> None:
    if message.text == "Назад":
        await state.set_state(AdminStates.menu)
        await message.answer("Меню", reply_markup=make_buttons(Buttons.menu))

    elif message.text == "Посмотреть календарь":
        with database.session() as session:
            events = (
                session.query(database.ActiveCalendar)
                .where(database.ActiveCalendar.date > datetime.now())
                .order_by(database.ActiveCalendar.date)
                .all()
            )
            if len(events) == 0:
                await state.set_state(AdminStates.menu)
                await message.answer(
                    Text.no_events, reply_markup=make_buttons(Buttons.menu)
                )
            else:
                text = ""
                for i in range(0, len(events)):
                    text += f"{i + 1}) {events[i]}"
                for i in range(
                    0, len(text) // 4096 + 1 if len(text) % 4096 != 0 else 0
                ):
                    await message.answer(
                        text[i * 4096 : (i + 1) * 4096],
                        reply_markup=make_buttons(Buttons.active_calendar, True),
                    )

    elif message.text == "Добавить событие":
        await state.set_state(AdminStates.active_calendar_add_datetime)
        await message.answer(
            Text.active_calendar_add_datetime, reply_markup=make_buttons()
        )

    elif message.text == "Удалить событие":
        await state.set_state(AdminStates.active_calendar_delete)
        with database.session() as session:
            events = (
                session.query(database.ActiveCalendar)
                .where(database.ActiveCalendar.date > datetime.now())
                .order_by(database.ActiveCalendar.date)
                .all()
            )
            await state.update_data(events=events)
        await message.answer(Text.active_calendar_delete, reply_markup=make_buttons())

    else:
        await message.answer(
            Text.active_calendar_error,
            reply_markup=make_buttons(Buttons.active_calendar, True),
        )


async def active_calendar_add_datetime_handler(
    message: Message, state: FSMContext
) -> None:
    if message.text == "Назад":
        await state.set_state(AdminStates.active_calendar)
        await message.answer(
            Text.active_calendar,
            reply_markup=make_buttons(Buttons.active_calendar, True),
        )

    else:
        try:
            datetime.strptime(message.text.strip(), "%d.%m.%Y %H:%M")
        except ValueError:
            await message.answer(
                Text.active_calendar_add_datetime_error, reply_markup=make_buttons()
            )
        else:
            date = datetime.strptime(message.text, "%d.%m.%Y %H:%M")
            if date < datetime.now():
                await message.answer(
                    Text.active_calendar_add_past_error, reply_markup=make_buttons()
                )
            else:
                await state.set_state(AdminStates.active_calendar_add_title)
                await state.update_data(date=date)
                await message.answer(
                    Text.active_calendar_add_title, reply_markup=make_buttons()
                )


async def active_calendar_add_title_handler(
    message: Message, state: FSMContext
) -> None:
    if message.text == "Назад":
        await state.set_state(AdminStates.active_calendar_add_title)
        await message.answer(
            Text.active_calendar_add_datetime, reply_markup=make_buttons()
        )

    else:
        await state.set_state(AdminStates.active_calendar_add_description)
        await state.update_data(title=message.text)
        await message.answer(
            Text.active_calendar_add_description, reply_markup=make_buttons()
        )


async def active_calendar_add_description_handler(
    message: Message, state: FSMContext
) -> None:
    if message.text == "Назад":
        await state.set_state(AdminStates.active_calendar_add_title)
        await message.answer(
            Text.active_calendar_add_title, reply_markup=make_buttons()
        )

    else:
        await state.set_state(AdminStates.active_calendar_add_confirm)
        await state.update_data(description=message.text)
        title = await state.get_value("title")
        date = await state.get_value("date")
        await message.answer(
            Text.active_calendar_add_confirm(date, title, message.text),
            reply_markup=make_buttons(Buttons.active_calendar_add_confirm, True),
        )


async def active_calendar_add_confirm_handler(
    message: Message, state: FSMContext
) -> None:
    if message.text == "Назад":
        await state.set_state(AdminStates.active_calendar_add_description)
        await message.answer(
            Text.active_calendar_add_description, reply_markup=make_buttons()
        )

    elif message.text == "Добавить":
        date = await state.get_value("date")
        title = await state.get_value("title")
        description = await state.get_value("description")

        with database.session() as session:
            session.add(
                database.ActiveCalendar(title=title, description=description, date=date)
            )
            session.commit()

        await state.clear()
        await state.set_state(AdminStates.menu)
        await message.answer(
            Text.active_calendar_add_success, reply_markup=make_buttons(Buttons.menu)
        )

    else:
        await message.answer(
            Text.active_calendar_add_confirm_error,
            reply_markup=make_buttons(Buttons.active_calendar_add_confirm, True),
        )


async def active_calendar_delete_handler(message: Message, state: FSMContext) -> None:
    if message.text == "Назад":
        await state.set_state(AdminStates.active_calendar)
        await message.answer(
            Text.active_calendar,
            reply_markup=make_buttons(Buttons.active_calendar, True),
        )

    else:
        events = await state.get_value("events")
        try:
            int(message.text.strip())
        except ValueError:
            await message.answer(
                Text.active_calendar_delete_error, reply_markup=make_buttons()
            )
        else:
            index = int(message.text.strip()) - 1
            if index < 0 or index >= len(events):
                await message.answer(
                    Text.active_calendar_delete_error, reply_markup=make_buttons()
                )
            else:
                await state.set_state(AdminStates.active_calendar_delete_confirm)
                await state.update_data(index=index)
                await message.answer(
                    Text.active_calendar_delete_confirm,
                    reply_markup=make_buttons(
                        Buttons.active_calendar_delete_confirm, True
                    ),
                )


async def active_calendar_delete_confirm_handler(
    message: Message, state: FSMContext
) -> None:
    if message.text == "Назад":
        await state.set_state(AdminStates.active_calendar_delete)
        await message.answer(Text.active_calendar_delete, reply_markup=make_buttons())

    elif message.text == "Удалить":
        events = await state.get_value("events")
        index = await state.get_value("index")

        with database.session() as session:
            session.execute(
                database.delete(database.ActiveCalendar).where(
                    database.ActiveCalendar.id == events[index].id
                )
            )
            session.commit()

        await state.clear()
        await state.set_state(AdminStates.menu)
        await message.answer(
            Text.active_calendar_delete_success, reply_markup=make_buttons(Buttons.menu)
        )

    else:
        await message.answer(
            Text.active_calendar_delete_confirm_error,
            reply_markup=make_buttons(Buttons.active_calendar_delete_confirm, True),
        )


async def mailing_handler(message: Message, state: FSMContext) -> None:
    if message.text == "Назад":
        await state.set_state(AdminStates.menu)
        await message.answer("Меню", reply_markup=make_buttons(Buttons.menu))

    else:
        await state.set_state(AdminStates.mailing_confirm)
        await state.update_data(mailing=message.text)
        buttons = [[KeyboardButton(text="Отправить")]]
        await message.answer(
            Text.mailing_confirm((await state.get_value("mailing_role")), message.text),
            reply_markup=make_buttons(buttons, True),
        )


async def mailing_confirm_handler(message: Message, state: FSMContext, bot) -> None:
    if message.text == "Назад":
        await state.set_state(AdminStates.mailing)
        await message.answer(
            Text.mailing(await state.get_value("mailing_role")),
            reply_markup=make_buttons(),
        )

    elif message.text == "Отправить":
        with database.session() as session:
            if await state.get_value("mailing_role") == "Ментор":
                for mentor in (
                    session.query(database.Mentor)
                    .filter(database.Mentor.verified)
                    .all()
                ):
                    await bot.send_message(
                        mentor.chat_id, text=await state.get_value("mailing")
                    )
            elif await state.get_value("mailing_role") == "Менти":
                for mentee in (
                    session.query(database.Mentee)
                    .filter(database.Mentee.verified)
                    .all()
                ):
                    await bot.send_message(
                        mentee.chat_id, text=await state.get_value("mailing")
                    )
        await state.set_state(AdminStates.menu)
        await message.answer(
            Text.mailing_finish, reply_markup=make_buttons(Buttons.menu)
        )


async def active_points_handler(message: Message, state: FSMContext) -> None:
    index = await state.get_value("active_points_index")
    users = await state.get_value("active_points_users")

    if message.text == "Назад":
        await state.set_state(AdminStates.menu)
        await message.answer("Меню", reply_markup=make_buttons(Buttons.menu))

    elif message.text == "Предыдущая":
        if index == 0:
            await message.answer(
                "Это первая страница",
                reply_markup=make_buttons(get_buttons(users, index), True),
            )
        else:
            new_index = index - 1
            await state.update_data(active_points_index=new_index)
            await message.answer(
                Text.active_points_user,
                reply_markup=make_buttons(get_buttons(users, new_index), True),
            )

    elif message.text == "Следующая":
        if index == (len(users) // 8 - 1 if len(users) % 8 == 0 else 0):
            await message.answer(
                "Это последняя страница",
                reply_markup=make_buttons(get_buttons(users, index), True),
            )
        else:
            new_index = index + 1
            await state.update_data(active_points_index=new_index)
            await message.answer(
                Text.active_points_user,
                reply_markup=make_buttons(get_buttons(users, new_index), True),
            )
    else:
        user = None

        for i in range(index * 8, min((index + 1) * 8, len(users))):
            info = message.text.strip().split()
            if (
                len(info) == 4
                and users[i].name == info[1]
                and users[i].surname == info[2]
            ):
                user = users[i]
                break

        if user is None:
            await message.answer(
                Text.active_points_error,
                reply_markup=make_buttons(get_buttons(users, index), True),
            )

        else:
            await state.set_state(AdminStates.active_points_users)
            await state.update_data(active_points_user=user)
            await message.answer(Text.active_points_amount, reply_markup=make_buttons())


async def active_points_users_handler(message: Message, state: FSMContext) -> None:
    index = await state.get_value("active_points_index")
    users = await state.get_value("active_points_users")
    user = await state.get_value("active_points_user")

    if message.text == "Назад":
        await state.set_state(AdminStates.active_points)
        await message.answer(
            Text.active_points_user,
            reply_markup=make_buttons(get_buttons(users, index), True),
        )

    elif message.text.isdigit() and int(message.text) >= 0:
        await state.set_state(AdminStates.active_points_confirm)
        await state.update_data(active_points_amount=int(message.text))
        buttons = [[KeyboardButton(text="Начислить")]]
        await message.answer(
            Text.active_points_print(user, int(message.text)),
            reply_markup=make_buttons(buttons, True),
        )

    else:
        await message.answer(
            Text.active_points_amount_error, reply_markup=make_buttons()
        )


async def active_points_confirm_handler(message: Message, state: FSMContext) -> None:
    user = await state.get_value("active_points_user")
    points = await state.get_value("active_points_amount")

    if message.text == "Назад":
        await state.set_state(AdminStates.active_points_users)
        await message.answer(Text.active_points_amount, reply_markup=make_buttons())

    elif message.text == "Начислить":
        await state.clear()
        await state.set_state(AdminStates.menu)
        with database.session() as session:
            if isinstance(user, database.Mentor):
                session.execute(
                    database.update(database.Mentor)
                    .where(database.Mentor.id == user.id)
                    .values(points=user.points + points)
                )
                session.commit()
            elif isinstance(user, database.Mentee):
                session.execute(
                    database.update(database.Mentee)
                    .where(database.Mentee.id == user.id)
                    .values(points=user.points + points)
                )
                session.commit()
        await message.answer(
            Text.active_points_confirm, reply_markup=make_buttons(Buttons.menu)
        )

    else:
        buttons = [[KeyboardButton(text="Начислить")]]
        await message.answer(
            Text.active_points_print(user, int(message.text)),
            reply_markup=make_buttons(buttons, True),
        )
