from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message, KeyboardButton, ReplyKeyboardMarkup, WebAppInfo

from app.core.config import settings
from app.games.catalogue import GAMES

router = Router()


@router.message(Command("start"))
async def start(message: Message) -> None:
    keyboard = None
    if settings.webapp_url.startswith("https://"):
        keyboard = ReplyKeyboardMarkup(
            keyboard=[[KeyboardButton(
                text="🎮 Open NexGames",
                web_app=WebAppInfo(url=settings.webapp_url),
            )]],
            resize_keyboard=True,
        )
    await message.answer(
        "🎮 <b>Welcome to NexGames!</b>\nPlay quick games, earn XP, and challenge friends.\n\n"
        "Use /games to see the game list.",
        reply_markup=keyboard,
    )


@router.message(Command("games"))
async def games(message: Message) -> None:
    lines = [f"• {game['name']} — {game['mode']}" for game in GAMES]
    await message.answer("<b>NexGames catalogue</b>\n" + "\n".join(lines))


@router.message(Command("profile"))
async def profile(message: Message) -> None:
    await message.answer(
        "👤 <b>Your profile</b>\nProfile stats and XP tracking are coming in the next build."
    )


@router.message(Command("help"))
async def help_command(message: Message) -> None:
    await message.answer(
        "<b>NexGames help</b>\n/start — Start the bot\n/games — Browse games\n"
        "/profile — View your profile\n/help — Show commands"
    )
