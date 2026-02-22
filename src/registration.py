import database
import utils

from utils import make_buttons

from aiogram.filters.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton, FSInputFile


class States(StatesGroup):
    # common and admin
    role = State()
    name = State()
    surname = State()
    email = State()
    phone = State()
    confirm = State()

    # mentor and mentee
    university = State()
    faculty = State()
    finish_year = State()
    cv = State()
    about = State()
    hobby = State()

    # mentor
    communicate_type = State()
    photo = State()
    additional_education = State()
    job = State()
    post = State()
    main_direction = State()
    specialization = State()
    recommendations = State()
    why_mentor = State()
    who_mentee = State()
    share_mentee = State()
    how_many = State()
    type = State()

    # mentee
    internship = State()
    job_experience = State()
    why_participate = State()
    what_find_out = State()
    what_positive_result = State()
    time_type = State()


async def get_admin_form(state: FSMContext) -> str:
    name = await state.get_value("name")
    surname = await state.get_value("surname")
    email = await state.get_value("email")
    phone = await state.get_value("phone")

    return f"{name} {surname}\nПочта: {email}\nТелефон: {phone}"


async def get_mentor_form(state: FSMContext) -> str:
    university = await state.get_value("university")
    faculty = await state.get_value("faculty")
    finish_year = await state.get_value("finish_year")
    about = await state.get_value("about")
    hobby = await state.get_value("hobby")
    additional_education = await state.get_value("additional_education")
    job = await state.get_value("job")
    post = await state.get_value("post")
    main_direction = await state.get_value("main_direction")
    specialization = await state.get_value("specialization")
    recommendations = await state.get_value("recommendations")
    why_mentor = await state.get_value("why_mentor")
    who_mentee = await state.get_value("who_mentee")
    share_mentee = await state.get_value("share_mentee")
    how_many = await state.get_value("how_many")
    type = await state.get_value("type")
    communicate_type = await state.get_value("communicate_type")

    return (
        f"{await get_admin_form(state)}\nПредпочтительная связь: {communicate_type}"
        f"Университет: {university}\n"
        f"Факультет: {faculty}\nГод окончания: {finish_year}\nО себе: {about}\n"
        f"Хобби {hobby}\nДополнительное образования: {additional_education}\n"
        f"Работа: {job}\nДолжность: {post}\nНаправление: {main_direction}\n"
        f"Специализация: {specialization}\nРекомендации: {recommendations}\n"
        f"Почему решили стать ментором: {why_mentor}\n"
        f"Кого хотите видеть в качестве менти: {who_mentee}\n"
        f"Чем хотели поделиться с менти: {share_mentee}\n"
        f"Сколько человек готовы взять: {how_many}\n"
        f"Тип менторинга: {type}"
    )


async def get_mentee_form(state: FSMContext) -> str:
    university = await state.get_value("university")
    faculty = await state.get_value("faculty")
    finish_year = await state.get_value("finish_year")
    about = await state.get_value("about")
    hobby = await state.get_value("hobby")
    internship = await state.get_value("internship")
    job_experience = await state.get_value("job_experience")
    why_participate = await state.get_value("why_participate")
    what_find_out = await state.get_value("what_find_out")
    what_positive_result = await state.get_value("what_positive_result")
    time_type = await state.get_value("time_type")

    return (
        f"{await get_admin_form(state)}\nУниверситет: {university}\n"
        f"Факультет: {faculty}\nГод окончания: {finish_year}\nО себе: {about}\n"
        f"Хобби {hobby}\nУчастие в стажировках: {internship}\n"
        f"Опыт работы: {job_experience}\nПочему участвуете: {why_participate}\n"
        f"Что хотите получить от программы: {what_find_out}\n"
        f"Что для вас положительный результат: {what_positive_result}\n"
        f"Тип менторинга: {time_type}"
    )


async def get_kwargs(fields, state) -> dict:
    kwargs = dict()
    for i in fields:
        kwargs[i] = await state.get_value(i)

    return kwargs


async def role_handler(message: Message, state: FSMContext) -> None:
    if message.text in ["Ментор", "Менти", "Админ"]:
        await state.update_data(role=message.text)
        await state.set_state(States.name)
        await message.answer("Напишите ваше имя", reply_markup=make_buttons())
    else:
        buttons = [
            [KeyboardButton(text="Ментор")],
            [KeyboardButton(text="Менти")],
            [KeyboardButton(text="Админ")],
        ]
        await message.answer(
            "Попробуйте еще раз. Выберите вашу роль",
            reply_markup=ReplyKeyboardMarkup(
                keyboard=buttons, resize_keyboard=True, one_time_keyboard=True
            ),
        )


async def name_handler(message: Message, state: FSMContext) -> None:
    if message.text == "Назад":
        await state.set_state(States.role)
        buttons = [
            [KeyboardButton(text="Ментор")],
            [KeyboardButton(text="Менти")],
            [KeyboardButton(text="Админ")],
        ]
        await message.answer(
            "Выберите вашу роль",
            reply_markup=ReplyKeyboardMarkup(
                keyboard=buttons, resize_keyboard=True, one_time_keyboard=True
            ),
        )
    else:
        await state.update_data(name=message.text)
        await state.set_state(States.surname)
        await message.answer("Напишите вашу фамилию", reply_markup=make_buttons())


async def surname_handler(message: Message, state: FSMContext) -> None:
    if message.text == "Назад":
        await state.set_state(States.name)
        await message.answer("Напишите ваше имя", reply_markup=make_buttons())
    else:
        await state.update_data(surname=message.text)
        await state.set_state(States.email)
        await message.answer(f"Напишите ваш e-mail", reply_markup=make_buttons())


async def email_handler(message: Message, state: FSMContext) -> None:
    if message.text == "Назад":
        await state.set_state(States.surname)
        await message.answer("Напишите вашу фамилию", reply_markup=make_buttons())
    elif utils.validate_email(message.text):
        await state.update_data(email=message.text)
        await state.set_state(States.phone)
        await message.answer("Напишите ваш номер телефона", reply_markup=make_buttons())
    else:
        await message.answer(
            "Неверный формат. Попробуйте еще раз", reply_markup=make_buttons()
        )


async def phone_handler(message: Message, state: FSMContext) -> None:
    if message.text == "Назад":
        await state.set_state(States.email)
        await message.answer(f"Напишите ваш e-mail", reply_markup=make_buttons())
    elif utils.validate_phone(message.text):
        role = await state.get_value("role")
        await state.update_data(phone=utils.format_phone(message.text))
        if role == "Ментор":
            await state.set_state(States.communicate_type)
            await message.answer(
                "Укажите предпочтительный вид связи (телеграм, email, телефон, whatsapp и т.д.)",
                reply_markup=make_buttons(),
            )
        elif role == "Менти":
            await state.set_state(States.university)
            await message.answer(
                "Напишите название вашего университета", reply_markup=make_buttons()
            )
        elif role == "Админ":
            await state.set_state(States.confirm)
            buttons = [[KeyboardButton(text="Отправить")]]
            await message.answer(
                f"Ваша анкета:\n{await get_admin_form(state)}",
                reply_markup=make_buttons(buttons, True),
            )
    else:
        await message.answer(
            "Неверный формат. Попробуйте еще раз", reply_markup=make_buttons()
        )


async def communicate_type_handler(message: Message, state: FSMContext) -> None:
    if message.text == "Назад":
        await state.set_state(States.phone)
        await message.answer("Напишите ваш номер телефона", reply_markup=make_buttons())

    else:
        await state.update_data(communicate_type=message.text)
        await state.set_state(States.university)
        await message.answer(
            "Напишите название вашего университета", reply_markup=make_buttons()
        )


async def university_handler(message: Message, state: FSMContext) -> None:
    role = await state.get_value("role")

    if message.text == "Назад":
        if role == "Ментор":
            await state.set_state(States.communicate_type)
            await message.answer(
                "Укажите предпочтительный вид связи (телеграм, email, телефон, whatsapp и т.д.)",
                reply_markup=make_buttons(),
            )
        elif role == "Менти":
            await state.set_state(States.phone)
            await message.answer(
                "Напишите ваш номер телефона", reply_markup=make_buttons()
            )
    else:
        await state.set_state(States.faculty)
        await state.update_data(university=message.text)
        await message.answer("Напишите ваш факультет", reply_markup=make_buttons())


async def faculty_handler(message: Message, state: FSMContext) -> None:
    if message.text == "Назад":
        await state.set_state(States.university)
        await message.answer(
            "Напишите название вашего университета", reply_markup=make_buttons()
        )
    else:
        await state.set_state(States.finish_year)
        await state.update_data(faculty=message.text)
        await message.answer("Напишите год окончания", reply_markup=make_buttons())


async def finish_year_handler(message: Message, state: FSMContext) -> None:
    if message.text == "Назад":
        await state.set_state(States.faculty)
        await message.answer("Напишите ваш факультет", reply_markup=make_buttons())
    elif utils.validate_finish_year(message.text):
        await state.update_data(finish_year=message.text)
        await state.set_state(States.cv)
        await message.answer("Отправьте ваше резюме", reply_markup=make_buttons())
    else:
        await message.answer(
            "Неверный формат. Попробуйте еще раз", reply_markup=make_buttons()
        )


async def cv_handler(message: Message, state: FSMContext) -> None:
    if message.text == "Назад":
        await state.set_state(States.finish_year)
        await message.answer("Напишите год окончания", reply_markup=make_buttons())
    else:
        if message.document is not None:
            await state.update_data(cv=message.document.file_id)
        else:
            await state.update_data(cv=message.text)
        await state.set_state(States.about)
        await message.answer("Расскажите о себе", reply_markup=make_buttons())


async def about_handler(message: Message, state: FSMContext) -> None:
    if message.text == "Назад":
        await state.set_state(States.cv)
        await message.answer("Отправьте ваше резюме", reply_markup=make_buttons())
    else:
        await state.update_data(about=message.text)
        await state.set_state(States.hobby)
        await message.answer("Расскажите о ваших хобби?", reply_markup=make_buttons())


async def hobby_handler(message: Message, state: FSMContext) -> None:
    if message.text == "Назад":
        await state.set_state(States.about)
        await message.answer("Расскажите о себе", reply_markup=make_buttons())
    else:
        await state.update_data(hobby=message.text)
        role = await state.get_value("role")
        if role == "Ментор":
            await state.set_state(States.photo)
            await message.answer("Отправьте ваше фото", reply_markup=make_buttons())
        elif role == "Менти":
            await state.set_state(States.internship)
            await message.answer(
                "Участие в практике/ стажировке/ летней школе. Расскажите о вашем опыте и обязанностях",
                reply_markup=make_buttons(),
            )


async def photo_handler(message: Message, state: FSMContext) -> None:
    if message.text == "Назад":
        await state.set_state(States.hobby)
        await message.answer("Расскажите о ваших хобби?", reply_markup=make_buttons())
    elif message.photo is not None:
        await state.set_state(States.additional_education)
        await state.update_data(photo=message.photo[0].file_id)
        await message.answer(
            "Есть ли дополнительное образование", reply_markup=make_buttons()
        )
    else:
        await message.answer(
            "Вы отправили не фото. Попробуйте еще раз", reply_markup=make_buttons()
        )


async def additional_education_handler(message: Message, state: FSMContext) -> None:
    if message.text == "Назад":
        await state.set_state(States.photo)
        await message.answer("Отправьте ваше фото", reply_markup=make_buttons())
    else:
        await state.set_state(States.job)
        await state.update_data(additional_education=message.text)
        await message.answer("Место работы", reply_markup=make_buttons())


async def job_handler(message: Message, state: FSMContext) -> None:
    if message.text == "Назад":
        await state.set_state(States.additional_education)
        await message.answer(
            "Есть ли дополнительное образование", reply_markup=make_buttons()
        )
    else:
        await state.set_state(States.post)
        await state.update_data(job=message.text)
        await message.answer("Должность", reply_markup=make_buttons())


main_directions_buttons = [
    [KeyboardButton(text="Наука")],
    [KeyboardButton(text="Бизнес/предпринимательство")],
    [KeyboardButton(text="Карьера")],
    [KeyboardButton(text="Жизненная навигация")],
]


async def post_handler(message: Message, state: FSMContext) -> None:
    if message.text == "Назад":
        await state.set_state(States.job)
        await message.answer("Место работы", reply_markup=make_buttons())
    else:
        await state.set_state(States.main_direction)
        await state.update_data(post=message.text)
        await message.answer(
            "Основное направление",
            reply_markup=make_buttons(main_directions_buttons, True),
        )


async def main_direction_handler(message: Message, state: FSMContext) -> None:
    if message.text == "Назад":
        await state.set_state(States.post)
        await message.answer("Должность", reply_markup=make_buttons())
    elif message.text in [
        "Наука",
        "Бизнес/предпринимательство",
        "Карьера",
        "Жизненная навигация",
    ]:
        await state.set_state(States.specialization)
        await state.update_data(main_direction=message.text)
        await message.answer("Специализация", reply_markup=make_buttons())
    else:
        await message.answer(
            "Попробуйте еще раз. Основное направление",
            reply_markup=make_buttons(main_directions_buttons, True),
        )


recommendations_buttons_text = [
    "Есть, от Клуба менторов Физтех-Союза",
    "Есть, от Партнера или Ассоциированного партнера Физтех-союза",
    "Есть, от двух выпускников МФТИ, являющихся участниками Физтех-союза",
    "Нет",
]
recommendations_buttons = [
    [KeyboardButton(text=i)] for i in recommendations_buttons_text
]


async def specialization_handler(message: Message, state: FSMContext) -> None:
    if message.text == "Назад":
        await state.set_state(States.main_direction)
        await message.answer(
            "Основное направление",
            reply_markup=make_buttons(main_directions_buttons, True),
        )
    else:
        await state.set_state(States.recommendations)
        await state.update_data(specialization=message.text)
        await message.answer(
            "Есть ли у вас рекомендации для вступления в Клуб менторов",
            reply_markup=make_buttons(recommendations_buttons, True),
        )


async def recommendations_handler(message: Message, state: FSMContext) -> None:
    if message.text == "Назад":
        await state.set_state(States.specialization)
        await message.answer("Специализация", reply_markup=make_buttons())
    elif message.text in recommendations_buttons_text:
        await state.set_state(States.why_mentor)
        await state.update_data(recommendations=message.text)
        await message.answer(
            "Почему решили стать ментором", reply_markup=make_buttons()
        )
    else:
        await message.answer(
            "Попробуйте еще раз. Есть ли у вас рекомендации для вступления в Клуб менторов",
            reply_markup=make_buttons(recommendations_buttons, True),
        )


async def why_mentor_handler(message: Message, state: FSMContext) -> None:
    if message.text == "Назад":
        await state.set_state(States.recommendations)
        await message.answer(
            "Есть ли у вас рекомендации для вступления в Клуб менторов",
            reply_markup=make_buttons(recommendations_buttons, True),
        )
    else:
        await state.set_state(States.who_mentee)
        await state.update_data(why_mentor=message.text)
        await message.answer(
            "Кого бы вы хотели видеть в качестве менти", reply_markup=make_buttons()
        )


async def who_mentee_handler(message: Message, state: FSMContext) -> None:
    if message.text == "Назад":
        await state.set_state(States.why_mentor)
        await message.answer(
            "Почему решили стать ментором", reply_markup=make_buttons()
        )
    else:
        await state.set_state(States.share_mentee)
        await state.update_data(who_mentee=message.text)
        await message.answer(
            "Чем бы хотел/мог поделиться с менти", reply_markup=make_buttons()
        )


async def share_mentee_handler(message: Message, state: FSMContext) -> None:
    if message.text == "Назад":
        await state.set_state(States.why_mentor)
        await message.answer(
            "Кого бы вы хотели видеть в качестве менти", reply_markup=make_buttons()
        )
    else:
        await state.set_state(States.how_many)
        await state.update_data(share_mentee=message.text)
        await message.answer(
            "Сколько человек готовы взять", reply_markup=make_buttons()
        )


async def how_many_handler(message: Message, state: FSMContext) -> None:
    if message.text == "Назад":
        await state.set_state(States.share_mentee)
        await message.answer(
            "Чем бы хотел/мог поделиться с менти", reply_markup=make_buttons()
        )
    else:
        await state.set_state(States.type)
        await state.update_data(how_many=message.text)
        buttons = [
            [KeyboardButton(text="Индивидуальный")],
            [KeyboardButton(text="Групповой")],
        ]
        await message.answer(
            "Индивидуальный/групповой менторинг",
            reply_markup=make_buttons(buttons, True),
        )


async def type_handler(message: Message, state: FSMContext) -> None:
    if message.text == "Назад":
        await state.set_state(States.share_mentee)
        await message.answer(
            "Сколько человек готовы взять", reply_markup=make_buttons()
        )

    elif message.text in ["Индивидуальный", "Групповой"]:
        await state.set_state(States.confirm)
        await state.update_data(type=message.text)
        buttons = [[KeyboardButton(text="Отправить")]]
        await message.answer(f"Ваша анкета:\n{await get_mentor_form(state)}")
        await message.answer_photo(await state.get_value("photo"), caption="Ваше фото")
        await database.send_cv(message, await state.get_value("cv"), None)
        await message.answer_document(
            FSInputFile("Согласие на обработку персональных данных.pdf"),
            caption="Нажимая отправить, вы принимаете согласие на обработку персональных данных",
            reply_markup=make_buttons(buttons, True),
        )

    else:
        buttons = [
            [KeyboardButton(text="Индивидуальный")],
            [KeyboardButton(text="Групповой")],
        ]
        await message.answer(
            "Попробуйте еще раз. Индивидуальный/групповой менторинг",
            reply_markup=make_buttons(buttons, True),
        )


async def internship_handler(message: Message, state: FSMContext) -> None:
    if message.text == "Назад":
        await state.set_state(States.hobby)
        await message.answer("Расскажите о ваших хобби?", reply_markup=make_buttons())
    else:
        await state.set_state(States.job_experience)
        await state.update_data(internship=message.text)
        await message.answer("Расскажите об опыте работы", reply_markup=make_buttons())


async def job_experience_handler(message: Message, state: FSMContext) -> None:
    if message.text == "Назад":
        await state.set_state(States.internship)
        await message.answer(
            "Участие в практике/ стажировке/ летней школе. Расскажите о вашем опыте и обязанностях",
            reply_markup=make_buttons(),
        )
    else:
        await state.set_state(States.why_participate)
        await state.update_data(job_experience=message.text)
        await message.answer(
            "Почему решили поучаствовать в программе", reply_markup=make_buttons()
        )


async def why_participate_handler(message: Message, state: FSMContext) -> None:
    if message.text == "Назад":
        await state.set_state(States.job_experience)
        await message.answer("Расскажите об опыте работы", reply_markup=make_buttons())
    else:
        await state.set_state(States.what_find_out)
        await state.update_data(why_participate=message.text)
        await message.answer(
            "Что хотите получить от программы", reply_markup=make_buttons()
        )


async def what_find_out_handler(message: Message, state: FSMContext) -> None:
    if message.text == "Назад":
        await state.set_state(States.why_participate)
        await message.answer(
            "Почему решили поучаствовать в программе", reply_markup=make_buttons()
        )
    else:
        await state.set_state(States.what_positive_result)
        await state.update_data(what_find_out=message.text)
        await message.answer(
            "Что для вас положительный результат", reply_markup=make_buttons()
        )


async def what_positive_result_handler(message: Message, state: FSMContext) -> None:
    if message.text == "Назад":
        await state.set_state(States.what_find_out)
        await message.answer(
            "Что хотите получить от программы", reply_markup=make_buttons()
        )
    else:
        await state.set_state(States.time_type)
        await state.update_data(what_positive_result=message.text)
        buttons = [
            [KeyboardButton(text="Разовая консультация")],
            [KeyboardButton(text="Постоянное менторство")],
        ]
        await message.answer(
            "Вам необходимо постоянное менторство (3-4 месяца) или разовая консультация?",
            reply_markup=make_buttons(buttons, True),
        )


async def time_type_handler(message: Message, state: FSMContext) -> None:
    if message.text == "Назад":
        await state.set_state(States.what_positive_result)
        await message.answer(
            "Что для вас положительный результат", reply_markup=make_buttons()
        )
    elif message.text in ["Разовая консультация", "Постоянное менторство"]:
        await state.set_state(States.confirm)
        await state.update_data(time_type=message.text)
        buttons = [[KeyboardButton(text="Отправить")]]
        await message.answer(f"Ваша анкета:\n{await get_mentee_form(state)}")
        await database.send_cv(message, await state.get_value("cv"), None)
        await message.answer_document(
            FSInputFile("Согласие на обработку персональных данных.pdf"),
            caption="Нажимая отправить, вы принимаете согласие на обработку персональных данных",
            reply_markup=make_buttons(buttons, True),
        )
    else:
        buttons = [
            [KeyboardButton(text="Разовая консультация")],
            [KeyboardButton(text="Постоянное менторство")],
        ]
        await message.answer(
            "Попробуйте еще раз. Вам необходимо постоянное менторство (3-4 месяца) или разовая консультация?",
            reply_markup=make_buttons(buttons, True),
        )


async def confirm_handler(message: Message, state: FSMContext) -> None:
    role = await state.get_value("role")
    if message.text == "Назад":
        if role == "Ментор":
            await state.set_state(States.type)
            buttons = [
                [KeyboardButton(text="Индивидуальный")],
                [KeyboardButton(text="Групповой")],
            ]
            await message.answer(
                "Индивидуальный/групповой менторинг",
                reply_markup=make_buttons(buttons, True),
            )
        elif role == "Менти":
            await state.set_state(States.time_type)
            buttons = [
                [KeyboardButton(text="Разовая консультация")],
                [KeyboardButton(text="Постоянное менторство")],
            ]
            await message.answer(
                "Вам необходимо постоянное менторство (3-4 месяца) или разовая консультация?",
                reply_markup=make_buttons(buttons, True),
            )
        elif role == "Админ":
            await state.set_state(States.phone)
            await message.answer(
                "Напишите ваш номер телефона", reply_markup=make_buttons()
            )
    elif message.text == "Отправить":
        chat_id = message.chat.id
        tg = "не указан"
        if message.from_user.username is not None:
            tg = f"@{message.from_user.username}"

        if role == "Админ":
            fields = ["name", "surname", "email", "phone"]
            with database.session() as session:
                session.add(
                    database.Admin(
                        **(await get_kwargs(fields, state)), chat_id=chat_id, tg=tg
                    )
                )
                session.commit()
        elif role == "Ментор":
            fields = [
                "name",
                "surname",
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
                "specialization",
                "recommendations",
                "why_mentor",
                "who_mentee",
                "share_mentee",
                "how_many",
                "type",
                "communicate_type",
            ]
            with database.session() as session:
                session.add(
                    database.Mentor(
                        **(await get_kwargs(fields, state)), chat_id=chat_id, tg=tg
                    )
                )
                session.commit()
        elif role == "Менти":
            fields = [
                "name",
                "surname",
                "email",
                "phone",
                "university",
                "faculty",
                "finish_year",
                "cv",
                "about",
                "hobby",
                "internship",
                "job_experience",
                "why_participate",
                "what_find_out",
                "what_positive_result",
                "time_type",
            ]
            with database.session() as session:
                session.add(
                    database.Mentee(
                        **(await get_kwargs(fields, state)), chat_id=chat_id, tg=tg
                    )
                )
                session.commit()
        await state.clear()
        await message.answer(
            "Ваша заявка отправлена и ожидает подтверждения, по готовности вам придет уведомление"
        )
    else:
        buttons = [[KeyboardButton(text="Отправить")]]
        await message.answer(
            f"Попробуйте еще раз", reply_markup=make_buttons(buttons, True)
        )
