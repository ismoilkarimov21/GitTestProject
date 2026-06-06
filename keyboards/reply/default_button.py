from aiogram.types import (
ReplyKeyboardMarkup,
KeyboardButton,
ReplyKeyboardRemove,
)
from aiogram.utils.keyboard import ReplyKeyboardBuilder

# __________________________________________
# Asosiy reply keyboard
# ___________________________________________

def main_reply_kb() -> ReplyKeyboardMarkup:

    builder = ReplyKeyboardBuilder()

    builder.row(
        KeyboardButton(text="📋 Menu"),
        KeyboardButton(text="ℹ️ Haqida"),
    )
    builder.row(
        KeyboardButton(text="📞 Kontakt"),
        KeyboardButton(text="⚙️ Sozlamalar"),
    )
    return builder.as_markup(
        resize_keyboard=True,
         input_field_placeholder="tanlov qiling..."
    )
# _______________________
# kantakt yuboruvchu keyboards
# _______________________

def contact_kb() -> ReplyKeyboardMarkup:
    builder = ReplyKeyboardBuilder()
    builder.row(
        KeyboardButton(
            text="📱 Raqamni yuborish",
            request_contact=True,
        )
    )
    builder.row(
        KeyboardButton(text="Bekor qilish"),
    )
    return builder.as_markup(
        resize_keyboard=True,
        one_time_keyboard=True,
    )

# _____________________________________
# lokatsiya sorash keyboards\
# _______________________________________

def location_kb() -> ReplyKeyboardMarkup:
    builder = ReplyKeyboardBuilder()
    builder.row(
        KeyboardButton(
            text="?? Lokatsiyani yuborish",
            request_location=True,
        )
    )
    builder.row(
        KeyboardButton(text="Orqaga"),
    )
    return builder.as_markup(
        resize_keyboard=True,
        one_time_keyboard=True,
    )

# _________________________
# keyboard yashirish
# ___________________________
def remove_kb() -> ReplyKeyboardRemove:
    return ReplyKeyboardRemove()