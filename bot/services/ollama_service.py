import re
import html

import httpx
from loguru import logger
from bot.core.config import settings

_THINK_RE = re.compile(r"<think>.*?</think>", re.DOTALL)


class OllamaService:
    """Service for interacting with Ollama API."""
    
    def __init__(self):
        self.base_url = settings.OLLAMA_BASE_URL
        self.model = settings.OLLAMA_MODEL
        self.system_prompt = settings.OLLAMA_SYSTEM_PROMPT

    @staticmethod
    def _sanitize(text: str) -> str:
        """Strip model reasoning tags and escape HTML for Telegram."""
        text = _THINK_RE.sub("", text).strip()
        return html.escape(text)

    async def generate(self, prompt: str, history: list[dict] | None = None) -> str:
        """
        Generate a response from Ollama model.
        
        Args:
            prompt: User's message
            history: Optional conversation history (list of message dicts)
            
        Returns:
            Generated response text (HTML-safe)
            
        Raises:
            Exception: If Ollama API call fails
        """
        messages = []
        
        if self.system_prompt:
            messages.append({
                "role": "system",
                "content": self.system_prompt
            })
        
        if history:
            messages.extend(history)
        
        messages.append({
            "role": "user",
            "content": prompt
        })
        
        payload = {
            "model": self.model,
            "messages": messages,
            "stream": False
        }
        
        try:
            logger.info(f"Sending request to Ollama: {self.model}")
            async with httpx.AsyncClient(timeout=120.0) as client:
                response = await client.post(
                    f"{self.base_url}/api/chat",
                    json=payload
                )
                response.raise_for_status()
                
                result = response.json()
                answer = result["message"]["content"]
                
                logger.info(f"Received response from Ollama ({len(answer)} chars)")
                return self._sanitize(answer)
                
        except httpx.TimeoutException:
            logger.error("Ollama request timed out")
            raise Exception("Request to Ollama timed out. Please try again.")
        except httpx.HTTPStatusError as e:
            logger.error(f"Ollama HTTP error: {e}")
            raise Exception(f"Ollama returned an error: {e.response.status_code}")
        except httpx.RequestError as e:
            logger.error(f"Ollama connection error: {e}")
            raise Exception("Could not connect to Ollama. Make sure it's running.")
        except Exception as e:
            logger.error(f"Unexpected error in Ollama service: {e}")
            raise Exception(f"Failed to generate response: {str(e)}")


ollama_service = OllamaService()
