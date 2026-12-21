"""Provider-neutral adapter for OpenAI-compatible chat-completions APIs."""
from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
from dataclasses import dataclass
from typing import Any


class ProviderError(RuntimeError):
    """A safe, user-facing model-provider error."""


@dataclass(frozen=True)
class ModelConfig:
    api_key: str
    model: str
    base_url: str = "https://api.openai.com/v1"
    timeout: float = 60.0

    @classmethod
    def from_environment(cls) -> "ModelConfig":
        key = os.environ.get("ERICA_MODEL_API_KEY", "").strip()
        model = os.environ.get("ERICA_MODEL_NAME", "gpt-4.1-mini").strip()
        base_url = os.environ.get("ERICA_MODEL_BASE_URL", "https://api.openai.com/v1").strip()
        if not key:
            raise ProviderError(
                "No model API key configured. Set ERICA_MODEL_API_KEY in your local environment."
            )
        if not model or not base_url.startswith("https://"):
            raise ProviderError("Model name and an HTTPS provider URL are required.")
        return cls(api_key=key, model=model, base_url=base_url.rstrip("/"))

    def complete(self, messages: list[dict[str, str]]) -> str:
        """Send messages to a compatible provider without logging credentials."""
        url = f"{self.base_url}/chat/completions"
        payload = json.dumps({
            "model": self.model,
            "messages": messages,
            "temperature": 0.7,
        }).encode("utf-8")
        request = urllib.request.Request(
            url,
            data=payload,
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                data: dict[str, Any] = json.loads(response.read().decode("utf-8"))
            answer = data["choices"][0]["message"]["content"]
            if not isinstance(answer, str) or not answer.strip():
                raise ProviderError("The model provider returned an empty response.")
            return answer.strip()
        except urllib.error.HTTPError as exc:
            # Never include request headers or the API key in an error message.
            if exc.code in (401, 403):
                raise ProviderError("The model provider rejected the API credentials or permissions.") from None
            if exc.code == 429:
                raise ProviderError("The model provider rate limit was reached. Try again shortly.") from None
            raise ProviderError(f"The model provider returned HTTP {exc.code}.") from None
        except urllib.error.URLError:
            raise ProviderError("ERICA could not reach the model provider. Check the connection and provider URL.") from None
        except (KeyError, IndexError, TypeError, json.JSONDecodeError):
            raise ProviderError("The model provider returned an unexpected response format.") from None
