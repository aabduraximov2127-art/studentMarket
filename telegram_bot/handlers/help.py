from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

router = Router()


@router.message(Command("help"))
async def cmd_help(message: Message) -> None:
    await message.answer(
        "Buyruqlar:\n"
        "/start — deep link tasdiqlash\n"
        "/verify — bog‘lash holati\n"
        "/profile — minimal profil\n"
        "/orders — buyurtmalar\n"
        "/products — e’lonlar\n"
        "/notifications — xabarlar\n"
        "/settings — sozlamalar\n"
        "/help — yordam"
    )
