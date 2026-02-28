from aiogram import Router
from aiogram.types import Message
from aiogram.enums import ChatAction
from loguru import logger

from bot.services.ollama_service import ollama_service

router = Router()


@router.message()
async def handle_message(message: Message) -> None:
    """Handle all text messages and generate responses via Ollama."""
    
    if not message.text:
        await message.answer("Please send a text message.")
        return
    
    user_text = message.text
    logger.info(f"Received message from user {message.from_user.id}: {user_text[:50]}...")
    
    try:
        await message.bot.send_chat_action(
            chat_id=message.chat.id,
            action=ChatAction.TYPING
        )
        
        response = await ollama_service.generate(prompt=user_text)
        
        await message.answer(response)
        logger.info(f"Sent response to user {message.from_user.id}")
        
    except Exception as e:
        error_message = f"Sorry, I encountered an error: {str(e)}"
        logger.error(f"Error processing message: {e}")
        await message.answer(error_message)
