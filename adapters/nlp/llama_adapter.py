from llama_cpp import Llama
from domain.ports.nlp_port import NLPPort

class LlamaAdapter(NLPPort):
    def __init__(self, model_path: str, system_prompt: str, n_ctx: int = 4096, chat_format: str = "mistral-instruct"):
        self.system_prompt = system_prompt
        self.llm = Llama(
            model_path=model_path,
            n_ctx=n_ctx,
            chat_format=chat_format
        )

    def ask(self, text: str) -> str:
        print("🤖 Sending to LLaMA...")

        # Ensure UTF-8 input (same as OpenAIGPTAdapter)
        if not isinstance(text, str):
            text = str(text)
        text = text.encode("utf-8", errors="ignore").decode("utf-8")

        messages = [
            {"role": "system", "content": self.system_prompt},
            {"role": "user", "content": text}
        ]

        resp = self.llm.create_chat_completion(
            messages=messages,
            max_tokens=200,
            temperature=0.8,
        )

        reply = resp["choices"][0]["message"]["content"]
        print(f"🗯️ LLaMA Reply: {reply}")
        return reply