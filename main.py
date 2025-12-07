from src.logger import Logger
from src.services.llm import LLM
from src.services.tts import TTS
from src.services.vision import Vision
from dotenv import load_dotenv

load_dotenv()
log = Logger()

def main():
    log.info("Carregando modelo")
    model: LLM = LLM()
    vision: Vision = Vision()
    voice_module: TTS = TTS()

    # while True:
    file_path: list[str] = vision.create_vision_context()

    log.info("Buscando resposta")
    resposta: str = model.answer(file_path)

    if not resposta:
        log.warn("Falha no carregamento da resposta, encerrando processo.")
        return 1
    
    log.info(f"Resposta obtida: {resposta}")
    log.info("Carregando modelo de voz")
    voice_module.speak(resposta)

if __name__ == "__main__":
    main()