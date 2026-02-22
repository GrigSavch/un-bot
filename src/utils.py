import re
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def format_phone(phone: str) -> str:
    result = ""
    for i in phone:
        if i.isdigit() or i == "+":
            result += i
    if result[0] == "8":
        result = "+7" + result[1:]
    elif result[0] == "7":
        result = "+" + result
    elif result[:2] == "+7":
        return result
    else:
        result = "+7" + result

    return result


def validate_phone(phone: str) -> bool:
    phone_regex = r"^(\+7|8|7)?\d{10}$"
    return re.match(phone_regex, format_phone(phone)) is not None


def validate_email(email: str) -> bool:
    email_regex = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    return re.match(email_regex, email) is not None


def validate_finish_year(year: str) -> bool:
    if not year.isdigit():
        return False
    return 1900 <= int(year) <= 2100


def make_buttons(buttons=None, add_back=False):
    back_button = [KeyboardButton(text="Назад")]
    if buttons is None:
        return ReplyKeyboardMarkup(
            keyboard=[back_button], resize_keyboard=True, one_time_keyboard=True
        )
    result = buttons.copy()
    if add_back:
        result.append(back_button)
    return ReplyKeyboardMarkup(
        keyboard=result, resize_keyboard=True, one_time_keyboard=True
    )


def get_buttons(items, function):
    buttons = []
    for item in items:
        buttons.append([KeyboardButton(text=function(item))])

    return buttons
