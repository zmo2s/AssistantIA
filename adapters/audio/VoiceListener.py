import io
import tempfile

from domain.ports.nlp_port import Avatar




import pyaudio
import whisper
from dotenv import load_dotenv

PLUGIN_NAME = "WavLipSync"
PLUGIN_DEV = "Leonard Antonin"
uri = "ws://127.0.0.1:8001"
TOKEN_FILE = "vtubestudio_token.json"
load_dotenv()

# Config
SAMPLE_RATE = 16000
FRAME_DURATION = 30  # ms
FRAME_SIZE = int(SAMPLE_RATE * FRAME_DURATION / 1000)  # 480 samples for 30ms
FORMAT = pyaudio.paInt16
CHANNELS = 1
VAD_MODE = 3  # 0 = least aggressive, 3 = most
TRIGGER_WORD = "Sophie"

# Convert audio list to float32 for whisper

import collections


model = whisper.load_model("base")



SAMPLE_RATE = 16000
FRAME_DURATION_MS = 30
FRAME_SIZE =  int(SAMPLE_RATE * FRAME_DURATION_MS / 1000) # 20 ms
FORMAT = pyaudio.paInt16
CHANNELS = 1
TRIGGER_WORD = "sophie"
MAX_SILENCE_DURATION_MS = 500  # 1.2 secondes
MAX_SILENCE_FRAMES = 5




import threading
import wave
import webrtcvad
import websockets
import requests
import pyaudio
import whisper
from elevenlabs.client import ElevenLabs
import os
import azure.cognitiveservices.speech as speechsdk
from dotenv import load_dotenv
from adapters.nlp.openai_adapter import OpenAIAdapter

PLUGIN_NAME = "WavLipSync"
PLUGIN_DEV = "Leonard Antonin"
uri = "ws://127.0.0.1:8001"
TOKEN_FILE = "vtubestudio_token.json"
load_dotenv()
import json
import uuid








import io
import numpy as np
import soundfile as sf
import sounddevice as sd
import asyncio








# Config
SAMPLE_RATE = 16000
FRAME_DURATION = 30  # ms
FRAME_SIZE = int(SAMPLE_RATE * FRAME_DURATION / 1000)  # 480 samples for 30ms
FORMAT = pyaudio.paInt16
CHANNELS = 1
VAD_MODE = 3  # 0 = least aggressive, 3 = most
TRIGGER_WORD = "Sophie"

#model = whisper.load_model("base")


SAMPLE_RATE = 16000
FRAME_DURATION_MS = 30
FRAME_SIZE =  int(SAMPLE_RATE * FRAME_DURATION_MS / 1000) # 20 ms
FORMAT = pyaudio.paInt16
CHANNELS = 1
TRIGGER_WORD = "sophie"
MAX_SILENCE_DURATION_MS = 500  # 1.2 secondes
MAX_SILENCE_FRAMES = 5





class VoiceListener:
    def __init__(self):
        try :
            self.vad = webrtcvad.Vad(3)
            self.p = pyaudio.PyAudio()
            device_index = 1

            for i in range(self.p.get_device_count()):
                info = self.p.get_device_info_by_index(i)
                name = info["name"]


                # Si le nom contient "Elgato Wave:3", on garde son index
                if "Mic In (Elgato Wave:3)" in name:
                    device_index = i
                    break
                print(f"{i}: {name} | inputs={info['maxInputChannels']} | rate={int(info['defaultSampleRate'])}")

            print(device_index)

            self.stream = self.p.open(format=FORMAT,
                                      channels=CHANNELS,
                                      rate=SAMPLE_RATE,
                                      input=True,
                                      frames_per_buffer=FRAME_SIZE,
                                      input_device_index=device_index)

            self.triggered = False
            self.ring_buffer = collections.deque(maxlen=int(1000 / FRAME_DURATION_MS))
            self.voiced_frames = []
            self.silence_count = 0
            self.SAMPLE_RATE = 16000
            self.FRAME_SIZE = int(SAMPLE_RATE * FRAME_DURATION_MS / 1000)
            print("ok123")
        except:
            print("An exception occurred")


    def detect_vocie1(self, audio_bytes_io: io.BytesIO):
        SAMPLE_RATE = 16000
        audio_bytes_io.seek(0)

        with wave.open(audio_bytes_io, 'rb') as wf:
            assert wf.getnchannels() == 1, "Audio doit être mono"
            assert wf.getframerate() == SAMPLE_RATE, "Audio doit être à 16000 Hz"
            frames = wf.readframes(wf.getnframes())

        audio_int16 = np.frombuffer(frames, dtype=np.int16)
        audio = audio_int16.astype(np.float32) / 32768.0
        audio = whisper.pad_or_trim(audio)

        result = model.transcribe(audio, language="fr", fp16=False)
        texte = result["text"].strip()

        if texte and texte != "...":
            print("🗣️ Voix réelle détectée:", texte)
            return True
        else:
            print("🔇 Aucun mot détecté.")
            return False

    def close(self):
        self.stream.stop_stream()
        self.stream.close()
        self.p.terminate()

    def recognize_from_microphone(self,audio_stream):

        # go back to start of BytesIO
        audio_stream.seek(0)

        # save to temporary wav file
        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp:
            tmp.write(audio_stream.read())
            tmp_path = tmp.name

        # transcribe using file path
        result = model.transcribe(tmp_path, language="fr", fp16=False)
        texte = result["text"].strip()
        return texte


        # speech_config = speechsdk.SpeechConfig(subscription=os.getenv('SPEECH_KEY'), region="francecentral")
        # speech_config.speech_recognition_language = "fr-FR"
        #
        # # Crée un flux push pour envoyer les données audio
        # push_stream = speechsdk.audio.PushAudioInputStream()
        # audio_config = speechsdk.audio.AudioConfig(stream=push_stream)
        #
        # recognizer = speechsdk.SpeechRecognizer(speech_config=speech_config, audio_config=audio_config)
        #
        # # Envoie les données WAV lues depuis le flux mémoire
        # push_stream.write(audio_stream.read())
        # push_stream.close()
        #
        # print("🔍 Reconnaissance en cours...")
        # result = recognizer.recognize_once_async().get()
        #
        # if result.reason == speechsdk.ResultReason.RecognizedSpeech:
        #     print("✅ Reconnu :", result.text)
        #     return result.text
        # elif result.reason == speechsdk.ResultReason.NoMatch:
        #     print("❌ Aucun résultat :", result.no_match_details)
        # elif result.reason == speechsdk.ResultReason.Canceled:
        #     print("🚫 Annulé :", result.cancellation_details.reason)
        #     if result.cancellation_details.reason == speechsdk.CancellationReason.Error:
        #         print("🛑 Détails de l'erreur1 :", result.cancellation_details.error_details)

    def listen_and_transcribe(self):
        print("🎙️ En attente de 'Sophie'...")

        self.ring_buffer = collections.deque(maxlen=15)  # ~300ms
        self.voiced_frames = []  # reset as list
        self.silence_count = 0
        self.triggered = False

        while True:
            frame = self.stream.read(FRAME_SIZE, exception_on_overflow=False)
            is_speech = self.vad.is_speech(frame, SAMPLE_RATE)

            if is_speech:
                if not self.triggered:
                    print("🔊 Voix détectée.")
                    self.triggered = True
                    self.voiced_frames.extend(self.ring_buffer)
                    self.ring_buffer.clear()

                self.voiced_frames.append(frame)
                self.silence_count = 0
            else:
                if self.triggered:
                    self.silence_count += 1
                    self.voiced_frames.append(frame)
                    if self.silence_count > 6:  # ~300ms silence
                        print("🛑 Fin de la phrase.")
                        break
                else:
                    self.ring_buffer.append(frame)

        # Combine audio frames
        audio = b''.join(self.voiced_frames)
        self.voiced_frames.clear()
        self.triggered = False
        self.silence_count = 0

        # Conversion en WAV
        wav_buffer = io.BytesIO()
        with wave.open(wav_buffer, 'wb') as wf:
            wf.setnchannels(1)
            wf.setsampwidth(2)  # 16-bit PCM
            wf.setframerate(SAMPLE_RATE)
            wf.writeframes(audio)

        wav_buffer.seek(0)
        print("✅ Buffer WAV prêt")

        # Vérifie que c'est bien une voix humaine
        if self.detect_vocie1(wav_buffer):  # si vrai = vraie voix détectée
            wav_buffer.seek(0)  # repositionner avant lecture
            texte = self.recognize_from_microphone(wav_buffer)
            print("📝 Transcription:", texte)
            return texte
        else:
            print("❌ Ce n'était pas une vraie voix.")
            return None
