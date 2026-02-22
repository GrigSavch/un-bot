import asyncio
import logging
import sys
import os

import start
import registration
import admin
import mentor
import mentee

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

bot = Bot(
    token=os.getenv("BOT_TOKEN"),
    default=DefaultBotProperties(parse_mode=ParseMode.HTML),
)
dp = Dispatcher()


@dp.message(CommandStart())
async def start_command_start_handler(message: Message, state: FSMContext) -> None:
    await start.command_start_handler(message, state)


@dp.message(start.States.first_time)
async def start_first_time_handler(message: Message, state: FSMContext) -> None:
    await start.first_time_handler(message, state)


@dp.message(registration.States.role)
async def registration_role_handler(message: Message, state: FSMContext) -> None:
    await registration.role_handler(message, state)


@dp.message(registration.States.name)
async def registration_name_handler(message: Message, state: FSMContext) -> None:
    await registration.name_handler(message, state)


@dp.message(registration.States.surname)
async def registration_surname_handler(message: Message, state: FSMContext) -> None:
    await registration.surname_handler(message, state)


@dp.message(registration.States.email)
async def registration_email_handler(message: Message, state: FSMContext) -> None:
    await registration.email_handler(message, state)


@dp.message(registration.States.phone)
async def registration_phone_handler(message: Message, state: FSMContext) -> None:
    await registration.phone_handler(message, state)


@dp.message(registration.States.communicate_type)
async def registration_communicate_type_handler(
    message: Message, state: FSMContext
) -> None:
    await registration.communicate_type_handler(message, state)


@dp.message(registration.States.university)
async def registration_university_handler(message: Message, state: FSMContext) -> None:
    await registration.university_handler(message, state)


@dp.message(registration.States.faculty)
async def registration_faculty_handler(message: Message, state: FSMContext) -> None:
    await registration.faculty_handler(message, state)


@dp.message(registration.States.finish_year)
async def registration_finish_year_handler(message: Message, state: FSMContext) -> None:
    await registration.finish_year_handler(message, state)


@dp.message(registration.States.cv)
async def registration_cv_handler(message: Message, state: FSMContext) -> None:
    await registration.cv_handler(message, state)


@dp.message(registration.States.about)
async def registration_about_handler(message: Message, state: FSMContext) -> None:
    await registration.about_handler(message, state)


@dp.message(registration.States.hobby)
async def registration_hobby_handler(message: Message, state: FSMContext) -> None:
    await registration.hobby_handler(message, state)


@dp.message(registration.States.photo)
async def registration_photo_handler(message: Message, state: FSMContext) -> None:
    await registration.photo_handler(message, state)


@dp.message(registration.States.additional_education)
async def registration_additional_education_handler(
    message: Message, state: FSMContext
) -> None:
    await registration.additional_education_handler(message, state)


@dp.message(registration.States.job)
async def registration_job_handler(message: Message, state: FSMContext) -> None:
    await registration.job_handler(message, state)


@dp.message(registration.States.post)
async def registration_post_handler(message: Message, state: FSMContext) -> None:
    await registration.post_handler(message, state)


@dp.message(registration.States.main_direction)
async def registration_main_direction_handler(
    message: Message, state: FSMContext
) -> None:
    await registration.main_direction_handler(message, state)


@dp.message(registration.States.specialization)
async def registration_specialization_handler(
    message: Message, state: FSMContext
) -> None:
    await registration.specialization_handler(message, state)


@dp.message(registration.States.recommendations)
async def registration_recommendations_handler(
    message: Message, state: FSMContext
) -> None:
    await registration.recommendations_handler(message, state)


@dp.message(registration.States.why_mentor)
async def registration_why_mentor_handler(message: Message, state: FSMContext) -> None:
    await registration.why_mentor_handler(message, state)


@dp.message(registration.States.who_mentee)
async def registration_who_mentee_handler(message: Message, state: FSMContext) -> None:
    await registration.who_mentee_handler(message, state)


@dp.message(registration.States.share_mentee)
async def registration_share_mentee_handler(
    message: Message, state: FSMContext
) -> None:
    await registration.share_mentee_handler(message, state)


@dp.message(registration.States.how_many)
async def registration_how_many_handler(message: Message, state: FSMContext) -> None:
    await registration.how_many_handler(message, state)


@dp.message(registration.States.type)
async def registration_type_handler(message: Message, state: FSMContext) -> None:
    await registration.type_handler(message, state)


@dp.message(registration.States.internship)
async def registration_internship_handler(message: Message, state: FSMContext) -> None:
    await registration.internship_handler(message, state)


@dp.message(registration.States.job_experience)
async def registration_job_experience_handler(
    message: Message, state: FSMContext
) -> None:
    await registration.job_experience_handler(message, state)


@dp.message(registration.States.why_participate)
async def registration_why_participate_handler(
    message: Message, state: FSMContext
) -> None:
    await registration.why_participate_handler(message, state)


@dp.message(registration.States.what_find_out)
async def registration_what_find_out_handler(
    message: Message, state: FSMContext
) -> None:
    await registration.what_find_out_handler(message, state)


@dp.message(registration.States.what_positive_result)
async def registration_what_positive_result_handler(
    message: Message, state: FSMContext
) -> None:
    await registration.what_positive_result_handler(message, state)


@dp.message(registration.States.time_type)
async def registration_time_type_handler(message: Message, state: FSMContext) -> None:
    await registration.time_type_handler(message, state)


@dp.message(registration.States.confirm)
async def registration_confirm_handler(message: Message, state: FSMContext) -> None:
    await registration.confirm_handler(message, state)


@dp.message(admin.AdminStates.menu)
async def admin_menu_handler(message: Message, state: FSMContext) -> None:
    await admin.menu_handler(message, state)


@dp.message(admin.AdminStates.registration_requests)
async def admin_registration_requests_handler(
    message: Message, state: FSMContext
) -> None:
    await admin.registration_requests_handler(message, state, bot)


@dp.message(admin.AdminStates.mentoring_requests)
async def admin_mentoring_requests_handler(message: Message, state: FSMContext) -> None:
    await admin.mentoring_requests_handler(message, state)


@dp.message(admin.AdminStates.active_calendar)
async def admin_active_calendar_handler(message: Message, state: FSMContext) -> None:
    await admin.active_calendar_handler(message, state)


@dp.message(admin.AdminStates.active_calendar_add_datetime)
async def admin_active_calendar_add_datetime_handler(
    message: Message, state: FSMContext
) -> None:
    await admin.active_calendar_add_datetime_handler(message, state)


@dp.message(admin.AdminStates.active_calendar_add_title)
async def admin_active_calendar_add_title_handler(
    message: Message, state: FSMContext
) -> None:
    await admin.active_calendar_add_title_handler(message, state)


@dp.message(admin.AdminStates.active_calendar_add_description)
async def admin_active_calendar_add_description_handler(
    message: Message, state: FSMContext
) -> None:
    await admin.active_calendar_add_description_handler(message, state)


@dp.message(admin.AdminStates.active_calendar_add_confirm)
async def admin_active_calendar_add_confirm_handler(
    message: Message, state: FSMContext
) -> None:
    await admin.active_calendar_add_confirm_handler(message, state)


@dp.message(admin.AdminStates.active_calendar_delete)
async def admin_active_calendar_delete_handler(
    message: Message, state: FSMContext
) -> None:
    await admin.active_calendar_delete_handler(message, state)


@dp.message(admin.AdminStates.active_calendar_delete_confirm)
async def admin_active_calendar_delete_confirm_handler(
    message: Message, state: FSMContext
) -> None:
    await admin.active_calendar_delete_confirm_handler(message, state)


@dp.message(admin.AdminStates.mailing)
async def admin_mailing_handler(message: Message, state: FSMContext) -> None:
    await admin.mailing_handler(message, state)


@dp.message(admin.AdminStates.mailing_confirm)
async def admin_mailing_confirm_handler(message: Message, state: FSMContext) -> None:
    await admin.mailing_confirm_handler(message, state, bot)


@dp.message(admin.AdminStates.active_points)
async def admin_active_points_handler(message: Message, state: FSMContext) -> None:
    await admin.active_points_handler(message, state)


@dp.message(admin.AdminStates.active_points_users)
async def admin_active_points_users_handler(
    message: Message, state: FSMContext
) -> None:
    await admin.active_points_users_handler(message, state)


@dp.message(admin.AdminStates.active_points_confirm)
async def admin_active_points_confirm_handler(
    message: Message, state: FSMContext
) -> None:
    await admin.active_points_confirm_handler(message, state)


@dp.message(mentor.MentorStates.menu)
async def mentor_menu_handler(message: Message, state: FSMContext) -> None:
    await mentor.menu_handler(message, state)


@dp.message(mentor.MentorStates.check_requests)
async def mentor_check_requests_handler(message: Message, state: FSMContext) -> None:
    await mentor.check_requests_handler(message, state)


@dp.message(mentor.MentorStates.check_requests_status)
async def mentor_check_requests_status_handler(
    message: Message, state: FSMContext
) -> None:
    await mentor.check_requests_status_handler(message, state, bot)


@dp.message(mentor.MentorStates.change_profile)
async def mentor_change_profile_handler(message: Message, state: FSMContext) -> None:
    await mentor.change_profile_handler(message, state)


@dp.message(mentor.MentorStates.change_profile_choose)
async def mentor_change_profile_choose_handler(
    message: Message, state: FSMContext
) -> None:
    await mentor.change_profile_choose_handler(message, state)


@dp.message(mentor.MentorStates.change_profile_confirm)
async def mentor_change_profile_confirm_handler(
    message: Message, state: FSMContext
) -> None:
    await mentor.change_profile_confirm_handler(message, state)


@dp.message(mentee.MenteeStates.menu)
async def mentee_menu_handler(message: Message, state: FSMContext) -> None:
    await mentee.menu_handler(message, state)


@dp.message(mentee.MenteeStates.my_requests)
async def mentee_my_requests_handler(message: Message, state: FSMContext) -> None:
    await mentee.my_requests_handler(message, state)


@dp.message(mentee.MenteeStates.my_requests_delete)
async def mentee_my_requests_delete_handler(
    message: Message, state: FSMContext
) -> None:
    await mentee.my_requests_delete_handler(message, state)


@dp.message(mentee.MenteeStates.make_request)
async def mentee_make_request_handler(message: Message, state: FSMContext) -> None:
    await mentee.make_request_handler(message, state)


@dp.message(mentee.MenteeStates.make_request_why_this_mentor)
async def mentee_make_request_why_this_mentor_handler(
    message: Message, state: FSMContext
) -> None:
    await mentee.make_request_why_this_mentor_handler(message, state)


@dp.message(mentee.MenteeStates.make_request_confirm)
async def mentee_make_request_confirm_handler(
    message: Message, state: FSMContext
) -> None:
    await mentee.make_request_confirm_handler(message, state, bot)


@dp.message(mentee.MenteeStates.mentor_list)
async def mentee_mentor_list_handler(message: Message, state: FSMContext) -> None:
    await mentee.mentor_list_handler(message, state)


@dp.message(mentee.MenteeStates.mentor_direction)
async def mentee_mentor_direction_handler(message: Message, state: FSMContext) -> None:
    await mentee.mentor_direction_handler(message, state)


@dp.message(mentee.MenteeStates.change_profile)
async def mentee_change_profile_handler(message: Message, state: FSMContext) -> None:
    await mentee.change_profile_handler(message, state)


@dp.message(mentee.MenteeStates.change_profile_choose)
async def mentee_change_profile_choose_handler(
    message: Message, state: FSMContext
) -> None:
    await mentee.change_profile_choose_handler(message, state)


@dp.message(mentee.MenteeStates.change_profile_confirm)
async def mentee_change_profile_confirm_handler(
    message: Message, state: FSMContext
) -> None:
    await mentee.change_profile_confirm_handler(message, state)


@dp.message()
async def default_handler(message: Message, state: FSMContext) -> None:
    await start_command_start_handler(message, state)


async def main() -> None:
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())
