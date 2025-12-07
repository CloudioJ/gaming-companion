from kokoro import KPipeline
import winsound
import soundfile as sf
import numpy as np

class TTS:
    def __init__(self):
        self.lang_code = "p" #Linguagem do modelo
        self.pipeline = KPipeline(lang_code=self.lang_code)

    def speak(self, text: str):
        generator = self.pipeline(text, voice='pf_dora')

        audio_chunks = []

        for gs, ps, audio in generator:
            audio_chunks.append(audio)

        audio_completo = np.concatenate(audio_chunks)
        sf.write('audio_completo.wav', audio_completo, samplerate=24000)
        winsound.PlaySound('audio_completo.wav', winsound.SND_FILENAME)
