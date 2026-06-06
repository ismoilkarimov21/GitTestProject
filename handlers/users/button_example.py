from aiogram import Router,F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import CommandStart,Command
from keyboards.inline import (
main_inline_kb,
confirm_kb,
paginate_kb,
)
from keyboards.reply import (
main_reply_kb,
contact_kb,
remove_kb
)
router = Router()

@router.message(Command("tugma"))
async def cmd_button(message: Message):
    await message.answer(
        "Assalomu alaykum! Pastdagi tugmalardan birini tanlang 👇",
        reply_markup=main_reply_kb(),
    )

# reply keyboard - tugmalar

@router.message(F.text=="📋 Menu")
async def reply_menu(message: Message):
    await message.answer("Siz Menyu tugmasini bosdingiz!")

@router.message(F.text=="ℹ️ Haqida")
async def reply_about(message: Message):
    await message.answer("Bu aiogram 3 template misoli.")

@router.message(F.text=="📞 Kontakt")
async def reply_cantact_request(message: Message):
    await message.answer("Telefon raqamingizni yuboring:",
        reply_markup=contact_kb())

@router.message(F.contact)
async def recived_contact(message: Message):
    phone = message.contact.phone_number
    await message.answer(
        f"Raxmat raqamigiz { phone }",
        reply_markup=main_reply_kb(),
    )


# inline tugmalar
@router.callback_query(F.data== "btn_info")
async def cb_info (callback:CallbackQuery):
    await callback.message.edit_text(
        "ℹ️ Bu bot aiogram 3 bilan yozilgan \n Orqaga qaytish uchun tugmani bosing.",
        reply_markup=confirm_kb("Orqaga", "back_main"),
    )
    await callback.answer()

@router.callback_query(F.data == "btn_settings")
async def cb_settings (callback: CallbackQuery):
    await callback.message.edit_text(
        "⚙️ Sozlamalar bo\'limi.\nSahifani tanlang:",
        reply_markup=paginate_kb(current_page=1, total_pages=5))
    await callback.answer()
@router.callback_query(F.data == "btn_help")
async def cb_help(callback: CallbackQuery):
    await callback.answer( "Yordam kerakmi? @Sobirov_311 ga yozing!", show_alert=True)

@router.callback_query(F.data == "btn_main")
async def cb_back (callback: CallbackQuery):
    await callback.message.edit_text(
        "Inline tugmalarni sinab koring 👇",
        reply_markup=main_inline_kb(),
    )
    await callback.answer()
@router.callback_query(F.data =="page_")
async def cb_paginate (callback: CallbackQuery):
    page= int(callback.data.split("_")[1])
    await callback.message.edit_text(
        f"⚙️ Sozlamalar - sahifa {page}/5",
        reply_markup=paginate_kb(current_page=page, total_pages=5)
    )
    await callback.answer(f"Sahifa {page}")


# keyboard Yashirish

@router.message(Command("hide"))
async def cb_hide_kb(message: Message):
    await message.answer(
        "Klaviatura yashirildi.",
        reply_markup=remove_kb(),

    )