from aiogram import Router
from aiogram.filters import CommandStart, Command
from aiogram.types import Message

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message) -> None:
    """Handle /start command."""
    welcome_text = (
        "👋 Welcome to TeleChat!\n\n"
        "I'm a bot powered by Ollama AI (qwen3 model).\n\n"
        "Just send me any message and I'll respond to you.\n\n"
        "Commands:\n"
        "/start - Show this message\n"
        "/help - Show help information"
    )
    await message.answer(welcome_text)


@router.message(Command("help"))
async def cmd_help(message: Message) -> None:
    """Handle /help command."""
    help_text = (
        "ℹ️ How to use TeleChat:\n\n"
        "Simply send me any text message and I'll generate a response using "
        "the Ollama AI model running locally.\n\n"
        "The model currently in use: qwen3\n\n"
        "Feel free to ask questions, have a conversation, or request assistance!"
    )
    await message.answer(help_text)
