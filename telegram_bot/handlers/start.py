from aiogram import Router
from aiogram.filters import Command, CommandObject, CommandStart
from aiogram.types import Message

from services.api import verify_telegram_token

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message, command: CommandObject) -> None:
    token = (command.args or "").strip()
    if not token:
        await message.answer(
            "StudentMarket botiga xush kelibsiz!\n"
            "Web’dan registratsiya qilib deep link orqali /start token yuboring.\n"
            "/help — yordam"
        )
        return

    result = await verify_telegram_token(token=token, telegram_id=message.from_user.id)
    if result.get("ok"):
        await message.answer(
            "Telegram akkauntingiz bog‘landi. Endi web’da login qilishingiz mumkin."
        )
    else:
        await message.answer(
            f"Tasdiqlash muvaffaqiyatsiz: {result.get('message', 'xato')}"
        )


@router.message(Command("verify"))
async def cmd_verify(message: Message) -> None:
    await message.answer(
        "Bog‘lash holati web API orqali tekshiriladi. "
        "Registratsiya deep linkidan foydalaning."
    )
