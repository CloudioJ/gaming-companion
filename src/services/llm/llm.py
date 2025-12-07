from src.services.tts import TTS
from src.utils import encode_image
from src.logger import Logger
from google import genai
from google.genai import types
# from ollama import Client, chat, ChatResponse
import os

log = Logger()

class LLM:
    def __init__(self):
        self.model = "gemini-2.5-flash-lite"
        self.client = genai.Client(
            api_key=os.getenv('GEMINI_API_KEY')
        )

    def answer(self, images: list[str]) -> str:

        system_prompt = """
        Você é um companheiro virtual que recebe imagens como contexto e faz uma interação com o usuário sobre o que ele esta fazendo e não apenas descrevendo o que tem na tela, seja jogando algo ou mexendo no computador normalmente.
        """

        contents = [
            types.Content(
                role="user",
                parts=[
                    types.Part.from_bytes(data=encode_image(image), mime_type="image/jpeg")
                ],
            ) for image in images
        ]

        tools = [
            types.Tool(googleSearch=types.GoogleSearch(
            )),
        ]

        generate_content_config = types.GenerateContentConfig(
            thinking_config=types.ThinkingConfig(
                thinking_budget=0
            ),
            system_instruction=types.Part.from_text(text=system_prompt)
        )

        log.info("Recebendo resposta do modelo")
        try:
            response = self.client.models.generate_content(
                model=self.model,
                contents=contents,
                config=generate_content_config
            )
        except Exception as e: 
            log.warn(f"Problema ao receber resposta: {e}")
            return ""
        
        resposta: str = response.text

        return resposta