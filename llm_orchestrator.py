import asyncio, random

def chunk_text(text, max_chars=12000):
    return [text[i:i+max_chars] for i in range(0, len(text or ""), max_chars)] or [""]

class LLMOrchestrator:
    def __init__(self, providers=None):
        self.providers = providers or ["gemini", "groq", "deepseek"]

    async def call_provider(self, provider, chunk):
        # Connect the provider SDK/API here; never invent extracted fields.
        raise NotImplementedError(provider)

    async def extract(self, text):
        errors=[]
        for provider in self.providers:
            for chunk in chunk_text(text):
                try:
                    return await self.call_provider(provider, chunk)
                except Exception as e:
                    errors.append((provider, str(e)))
                    await asyncio.sleep(random.uniform(.2,.8))
        raise RuntimeError(f"All providers failed: {errors}")
