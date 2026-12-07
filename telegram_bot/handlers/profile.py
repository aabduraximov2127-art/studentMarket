from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

router = Router()


@router.message(Command("profile"))
async def cmd_profile(message: Message) -> None:
    user = message.from_user
    await message.answer(
        f"Telegram ID: {user.id}\n"
        f"Ism: {user.full_name}\n"
        "To‘liq profil web ilovada."
    )


@router.message(Command("orders"))
async def cmd_orders(message: Message) -> None:
    await message.answer("Buyurtmalar ro‘yxati — keyingi bosqichda API orqali.")


@router.message(Command("products"))
async def cmd_products(message: Message) -> None:
    await message.answer("Seller e’lonlari — keyingi bosqichda.")


@router.message(Command("notifications"))
async def cmd_notifications(message: Message) -> None:
    await message.answer("Bildirishnomalar — keyingi bosqichda.")


@router.message(Command("settings"))
async def cmd_settings(message: Message) -> None:
    await message.answer("Til va xabar sozlamalari — keyingi bosqichda.")
