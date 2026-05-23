from aiogram import Bot
from aiogram.methods.set_my_commands import BotCommand
from aiogram.types import BotCommandScopeAllPrivateChats


async def set_default_commands(bot: Bot):
    commands = [
        BotCommand(command="/start", description="Botni ishga tushirish"),
        BotCommand(command="/help", description="Yordam"),
        BotCommand(command="/translate", description="Tarjima"),
        BotCommand(command="/ob_havo", description="Ob-havo"),
        BotCommand(command="/dollar", description="Dollar kursi"),
        BotCommand(command="/vaqt", description="Hozirgi vaqt"),
        BotCommand(command="/soat", description="Soat"),
    ]
    await bot.set_my_commands(commands=commands, scope=BotCommandScopeAllPrivateChats())
