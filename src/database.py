import aiogram.exceptions
from sqlalchemy import create_engine, ForeignKey
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import Column, Integer, String, Boolean, DateTime
from datetime import datetime, UTC
from sqlalchemy.orm import sessionmaker
from sqlalchemy import select, delete, update
from aiogram.types import Message

engine = create_engine("sqlite:///database.db", echo=True)
session = sessionmaker(autoflush=False, bind=engine)


async def send_cv(message: Message, cv, buttons):
    try:
        await message.answer_document(cv, caption="Резюме", reply_markup=buttons)
    except aiogram.exceptions.TelegramBadRequest:
        await message.answer(f"<b>Резюме: </b>\n{cv}", reply_markup=buttons)


class Base(DeclarativeBase):
    pass


class Admin(Base):
    __tablename__ = "admins"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    surname = Column(String, nullable=False)
    email = Column(String, nullable=False)
    phone = Column(String, nullable=False)

    chat_id = Column(Integer, nullable=False, unique=True)
    tg = Column(String, nullable=False, default="не указан")
    verified = Column(Boolean, nullable=False, default=False)
    status = Column(String, nullable=False, default="Не рассмотрена")
    change_required = Column(Boolean, nullable=False, default=False)
    created_ts = Column(DateTime, nullable=False, default=datetime.now(UTC))

    async def show_in_chat(self, message: Message, buttons, as_admin=False):
        text = (
            f"<b>Админ</b> - {self.name} {self.surname}\n\n"
            f"<b>Почта:</b> {self.email}\n<b>Телефон:</b> {self.phone}\n"
        )

        await message.answer(text, reply_markup=buttons)


class Mentor(Base):
    __tablename__ = "mentors"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    surname = Column(String, nullable=False)
    email = Column(String, nullable=False)
    phone = Column(String, nullable=False)
    university = Column(String, nullable=False)
    faculty = Column(String, nullable=False)
    finish_year = Column(Integer, nullable=False)
    cv = Column(String, nullable=False)
    about = Column(String, nullable=False)
    hobby = Column(String, nullable=False)
    photo = Column(String, nullable=False)
    additional_education = Column(String, nullable=False)
    job = Column(String, nullable=False)
    post = Column(String, nullable=False)
    main_direction = Column(String, nullable=False)
    specialization = Column(String, nullable=False)
    recommendations = Column(String, nullable=False)
    why_mentor = Column(String, nullable=False)
    who_mentee = Column(String, nullable=False)
    share_mentee = Column(String, nullable=False)
    how_many = Column(String, nullable=False)
    type = Column(String, nullable=False)
    communicate_type = Column(String, nullable=False)

    chat_id = Column(Integer, nullable=False, unique=True)
    tg = Column(String, nullable=False, default="не указан")
    verified = Column(Boolean, nullable=False, default=False)
    status = Column(String, nullable=False, default="Не рассмотрена")
    change_required = Column(Boolean, nullable=False, default=False)
    created_ts = Column(DateTime, nullable=False, default=datetime.now(UTC))
    points = Column(Integer, nullable=False, default=0)

    async def show_in_chat(self, message: Message, buttons, as_admin=False):
        contacts = ""
        if as_admin:
            contacts = (
                f"<b>Почта:</b> {self.email}\n<b>Телефон:</b> {self.phone}\n"
                f"<b>Телеграм:</b> {self.tg}\n"
                f"<b>Предпочтительная связь:</b> {self.communicate_type}\n"
            )
        text = (
            f"<b>Ментор</b> - {self.name} {self.surname}\n\n"
            f"{contacts}"
            f"<b>Университет:</b> {self.university}\n"
            f"<b>Факультет:</b> {self.faculty}\n"
            f"<b>Год окончания:</b> {self.finish_year}\n"
            f"<b>О себе:</b> {self.about}\n<b>Хобби:</b> {self.hobby}\n"
            f"<b>Доп. образование:</b> {self.additional_education}\n"
            f"<b>Работа:</b> {self.job}\n<b>Должность:</b> {self.post}\n"
            f"<b>Основное направление:</b> {self.main_direction}\n"
            f"<b>Специализация:</b> {self.specialization}\n"
            f"<b>Рекомендации:</b> {self.recommendations}\n"
            f"<b>Почему решил стать ментором:</b> {self.why_mentor}\n"
            f"<b>Кого хочет в менти:</b> {self.who_mentee}\n"
            f"<b>Чем готов еще поделиться:</b> {self.share_mentee}\n"
            f"<b>Сколько человек готов взять:</b> {self.how_many}\n"
            f"<b>Тип менторинга:</b> {self.type}\n"
        )

        await message.answer_photo(self.photo)
        for i in range(0, len(text) // 4096 + 1 if len(text) % 4096 != 0 else 0):
            await message.answer(text[i * 4096 : (i + 1) * 4096], parse_mode="HTML")
        await send_cv(message, self.cv, buttons)


class Mentee(Base):
    __tablename__ = "mentees"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    surname = Column(String, nullable=False)
    email = Column(String, nullable=False)
    phone = Column(String, nullable=False)
    university = Column(String, nullable=False)
    faculty = Column(String, nullable=False)
    finish_year = Column(Integer, nullable=False)
    cv = Column(String, nullable=False)
    about = Column(String, nullable=False)
    hobby = Column(String, nullable=False)
    internship = Column(String, nullable=False)
    job_experience = Column(String, nullable=False)
    why_participate = Column(String, nullable=False)
    what_find_out = Column(String, nullable=False)
    what_positive_result = Column(String, nullable=False)
    time_type = Column(String, nullable=False)

    chat_id = Column(Integer, nullable=False, unique=True)
    tg = Column(String, nullable=False, default="не указан")
    verified = Column(Boolean, nullable=False, default=False)
    status = Column(String, nullable=False, default="Не рассмотрена")
    change_required = Column(Boolean, nullable=False, default=False)
    created_ts = Column(DateTime, nullable=False, default=datetime.now(UTC))
    points = Column(Integer, nullable=False, default=0)

    async def show_in_chat(self, message: Message, buttons, as_admin=False):
        text = (
            f"<b>Менти</b> - {self.name} {self.surname}\n\n"
            f"<b>Почта:</b> {self.email}\n<b>Телефон:</b> {self.phone}\n"
            f"<b>Телеграм:</b> {self.tg}\n"
            f"<b>Университет:</b> {self.university}\n"
            f"<b>Факультет:</b> {self.faculty}\n"
            f"<b>Год окончания:</b> {self.finish_year}\n"
            f"<b>О себе:</b> {self.about}\n<b>Хобби:</b> {self.hobby}\n"
            f"<b>Участие в стажировках/практиках:</b> {self.internship}\n"
            f"<b>Опыт работы:</b> {self.job_experience}\n"
            f"<b>Почему решил участвовать:</b> {self.why_participate}\n"
            f"<b>Что хочет получить от программы:</b> {self.what_find_out}\n"
            f"<b>Что является положительным результатом:</b> "
            f"{self.what_positive_result}\n"
            f"<b>Тип менторинга:</b> {self.time_type}\n"
        )

        for i in range(0, len(text) // 4096 + 1 if len(text) % 4096 != 0 else 0):
            await message.answer(text[i * 4096 : (i + 1) * 4096], parse_mode="HTML")
        await send_cv(message, self.cv, buttons)


class Request(Base):
    __tablename__ = "requests"

    id = Column(Integer, primary_key=True, index=True)
    mentor_id = Column(Integer, ForeignKey("mentors.id"))
    mentee_id = Column(Integer, ForeignKey("mentees.id"))
    why_this_mentor = Column(String, nullable=False)
    status = Column(String, nullable=False, default="Не рассмотрена")
    created_ts = Column(DateTime, nullable=False, default=datetime.now(UTC))

    async def show_in_admin_chat(self, message: Message, buttons):
        global session
        with session() as db:
            request, mentor, mentee = (
                db.query(Request, Mentor, Mentee)
                .join(Mentor, Request.mentor_id == Mentor.id)
                .join(Mentee, Request.mentee_id == Mentee.id)
                .filter(Request.id == self.id)
                .one()
            )

            await message.answer("Анкета менти:")
            await mentee.show_in_chat(message, None, True)
            await message.answer("Анкета ментора:")
            await mentor.show_in_chat(message, None, True)
            text = (
                f"<b>Менти выбрал этого ментора, потому что:</b> {request.why_this_mentor}\n"
                f"<b>Статус:</b> {request.status}"
            )
            await message.answer(text, reply_markup=buttons, parse_mode="HTML")

    async def show_in_mentor_chat(self, message: Message, buttons):
        global session
        with session() as db:
            request, mentor, mentee = (
                db.query(Request, Mentor, Mentee)
                .join(Mentor, Request.mentor_id == Mentor.id)
                .join(Mentee, Request.mentee_id == Mentee.id)
                .filter(Request.id == self.id)
                .one()
            )

            await mentee.show_in_chat(message, buttons=None)
            text = (
                f"<b>Выбрал вас, потому что:</b> {request.why_this_mentor}\n"
                f"<b>Статус:</b> {request.status}"
            )
            await message.answer(text, reply_markup=buttons, parse_mode="HTML")

    async def show_in_mentee_chat(self, message: Message, buttons):
        global session
        with session() as db:
            request, mentor, mentee = (
                db.query(Request, Mentor, Mentee)
                .join(Mentor, Request.mentor_id == Mentor.id)
                .join(Mentee, Request.mentee_id == Mentee.id)
                .filter(Request.id == self.id)
                .one()
            )

            text = (
                f"<b>Ментор:</b> {mentor.name} {mentor.surname} "
                f"<i>(Подробнее в списке менторов)</i>\n"
                f"<b>Вы хотите к этому ментору, потому что:</b> "
                f"{request.why_this_mentor}\n"
                f"<b>Статус:</b> {request.status}"
            )
            await message.answer(text, reply_markup=buttons, parse_mode="HTML")
            if request.status == "Принята":
                contacts = (
                    f"<b>Контакты для связи:</b>\n\n<b>Email: </b>{mentor.email}\n<b>"
                    f"Phone:</b>{mentor.phone}\n<b>Телеграм:</b> {mentor.tg}\n"
                    f"<b>Предпочтительная связь: {mentor.communicate_type}</b>\n"
                )
                await message.answer(contacts, reply_markup=buttons, parse_mode="HTML")

    async def notify_mentee(self, bot):
        global session
        with session() as db:
            request, mentor, mentee = (
                db.query(Request, Mentor, Mentee)
                .join(Mentor, Request.mentor_id == Mentor.id)
                .join(Mentee, Request.mentee_id == Mentee.id)
                .filter(Request.id == self.id)
                .one()
            )

        await bot.send_message(mentee.chat_id, text="Статус вашей заявки изменен")


class ActiveCalendar(Base):
    __tablename__ = "active_calendar"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String, nullable=False)
    date = Column(DateTime, nullable=False)

    def __repr__(self):
        return f"<b>{self.date}</b>\n<i>{self.title}</i>\n{self.description}\n\n"


Base.metadata.create_all(bind=engine)


async def get_user_from_chat_id(chat_id: int):
    with session() as db:
        user = db.query(Admin).filter(Admin.chat_id == chat_id).first()
        if user is not None:
            return user
        user = db.query(Mentor).filter(Mentor.chat_id == chat_id).first()
        if user is not None:
            return user
        user = db.query(Mentee).filter(Mentee.chat_id == chat_id).first()
        if user is not None:
            return user

    return None
