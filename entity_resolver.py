import re, unicodedata

class EntityResolver:
    def __init__(self):
        self.seed = {
            "openai":"OpenAI", "open ai":"OpenAI", "openai inc":"OpenAI",
            "anthropic":"Anthropic", "deepmind":"Google DeepMind",
            "google deepmind":"Google DeepMind"
        }

    def normalize(self, value):
        value=unicodedata.normalize("NFKD", value or "").lower().replace("&"," and ")
        value=re.sub(r"[^a-z0-9 ]+"," ",value)
        value=re.sub(r"\b(inc|llc|ltd|corp|corporation)\b"," ",value)
        return re.sub(r"\s+"," ",value).strip()

    def resolve(self, raw):
        n=self.normalize(raw)
        return self.seed.get(n, raw.strip())
