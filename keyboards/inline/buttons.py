from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder

inline_keyboard = [[
    InlineKeyboardButton(text="✅ Yes", callback_data='yes'),
    InlineKeyboardButton(text="❌ No", callback_data='no')
]]
are_you_sure_markup = InlineKeyboardMarkup(inline_keyboard=inline_keyboard)


# asosiy inline keyboard

def main_inline_kb()-> InlineKeyboardMarkup:
    builder =InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text=" ❕Ma'lumot", callback_data="btn_info"),
        InlineKeyboardButton(text="⚙️ Sozlamalar", callback_data="btn_settings"),
    )
    builder.row(
        InlineKeyboardButton(text="❓ Yordam",callback_data="btn_help"),
    )
    builder.row(
        InlineKeyboardButton(text="🌐 Web Sayt",url="https://kun.uz"),
    )
    return builder.as_markup()

# tasdiqlash keyboard (ha/Yok)

def confirm_kb(back_text:str="⬅️ Orqaga", back_cb : str= "back_main") -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="✅ Ha", callback_data='confirm_yes'),
        InlineKeyboardButton(text="❌ Yo'q", callback_data='confirm_no'),
    )
    builder.row(
        InlineKeyboardButton(text=back_text, callback_data=back_cb),
    )
    return builder.as_markup()



# Pagination keyboard


def paginate_kb( current_page:int,total_pages:int) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    nav_buttons = []
    if current_page > 1:
        nav_buttons.append(
            InlineKeyboardButton(text="◀️ Orqaga",callback_data=f"page_{current_page-1}")
        )

    nav_buttons.append(
        InlineKeyboardButton(text=f"{current_page}/{total_pages}", callback_data=f"page_current")

    )
    if current_page<total_pages:
        nav_buttons.append(
            InlineKeyboardButton(text="Orqaga ▶️", callback_data=f"page_{current_page + 1}")

        )
    builder.row(*nav_buttons)
    builder.row(
        InlineKeyboardButton(text="🏠 Bosh sahifa " ,callback_data="back_main"),
    )
    return builder.as_markup()

def list_kb(
    items: list[dict],
    back_cb: str = "back_main"
) -> InlineKeyboardMarkup:

    builder = InlineKeyboardBuilder()

    for item in items:
        builder.row(
            InlineKeyboardButton(
                text=item["text"],
                callback_data=item["callback_data"]
            )
        )

    builder.row(
        InlineKeyboardButton(
            text="⬅️ Orqaga",
            callback_data=back_cb
        )
    )

    return builder.as_markup()