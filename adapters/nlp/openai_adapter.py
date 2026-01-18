from domain.ports.nlp_port import NLPPort
import os
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

class OpenAIAdapter(NLPPort):
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPEN_AI_KEY"))

    def ask(self, text) -> str:
        print("🤖 Sending to ChatGPT...")

        # S'assurer que le texte est une chaîne encodée proprement en UTF-8
        if not isinstance(text, str):
            text = str(text)
        text = text.encode("utf-8", errors="ignore").decode("utf-8")

        file_path = "Model/personnality1.txt"
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                localfile_content = f.read()
        except FileNotFoundError:
            print(f"❌ File not found: {file_path}")
            localfile_content = "You are a helpful assistant."

        response = self.client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {
                    "role": "system",
                    "content": localfile_content
                },
                {
                    "role": "user",
                    "content": text
                }
            ]
        )
        reply = response.choices[0].message.content
        print(f"🗯️ GPT Reply: {reply}")
        return reply