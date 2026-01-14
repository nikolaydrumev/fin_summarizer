import json
import re
import requests
from src.config import SETTINGS

class LlamaClient:
    """
    Default: works with Ollama endpoint:
      POST {LLAMA_BASE_URL}/api/generate
      body: { "model": "...", "prompt": "...", "stream": false }
      returns: { "response": "text..." }

    If your endpoint differs, adjust `call()` accordingly.
    """

    def __init__(self):
        self.base_url = SETTINGS.llama_base_url
        self.model = SETTINGS.llama_model
        self.timeout = SETTINGS.llama_timeout_sec

    def call(self, prompt: str) -> str:
        url = f"{self.base_url}/api/generate"
        payload = {"model": self.model, "prompt": prompt, "stream": False}
        r = requests.post(url, json=payload, timeout=self.timeout)
        r.raise_for_status()
        data = r.json()
        return data.get("response", "").strip()

    def json_call(self, prompt: str) -> dict:
        text = self.call(prompt)

        try:
            return json.loads(text)
        except Exception:
            pass

        m = re.search(r"\{.*\}", text, flags=re.DOTALL)
        if not m:
            raise ValueError("Model did not return JSON.")
        return json.loads(m.group(0))
