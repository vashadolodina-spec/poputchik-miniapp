import hashlib
import json
import logging

import requests

from app.config import settings
from app.redis_client import redis_client
from app.utils.http_client import with_retries

logger = logging.getLogger("poputchik.yandex_gpt")


def _cache_key(prompt: str) -> str:
    digest = hashlib.sha256(prompt.encode()).hexdigest()
    return f"gpt:cache:{digest}"


def generate_route_variants(prompt: str) -> dict:
    cache_key = _cache_key(prompt)
    cached = redis_client.get(cache_key)
    if cached:
        return json.loads(cached)

    if not settings.yandex_gpt_api_key or not settings.yandex_gpt_folder_id:
        raise ValueError("Yandex GPT credentials are not configured")

    endpoint = "https://llm.api.cloud.yandex.net/foundationModels/v1/completion"
    payload = {
        "modelUri": f"gpt://{settings.yandex_gpt_folder_id}/yandexgpt/latest",
        "completionOptions": {"stream": False, "temperature": 0.2, "maxTokens": 2200},
        "messages": [
            {
                "role": "system",
                "text": (
                    "Верни только JSON с ключами fast, rich, gastro. "
                    "Каждый вариант должен содержать total_time_hours и массив stops "
                    "(time, name, coords, duration_min, price, description)."
                ),
            },
            {"role": "user", "text": prompt},
        ],
    }
    headers = {"Authorization": f"Api-Key {settings.yandex_gpt_api_key}"}
    response = with_retries(
        lambda: requests.post(endpoint, headers=headers, json=payload, timeout=45),
        operation="yandex.gpt.generate_route_variants",
    )
    response.raise_for_status()
    data = response.json()
    text = data["result"]["alternatives"][0]["message"]["text"]
    parsed = json.loads(text)
    redis_client.setex(cache_key, 60 * 60 * 24, json.dumps(parsed))
    return parsed


def generate_facts(place_name: str) -> list[str]:
    if not settings.yandex_gpt_api_key or not settings.yandex_gpt_folder_id:
        return [f"{place_name}: место с интересной историей."]

    endpoint = "https://llm.api.cloud.yandex.net/foundationModels/v1/completion"
    payload = {
        "modelUri": f"gpt://{settings.yandex_gpt_folder_id}/yandexgpt/latest",
        "completionOptions": {"stream": False, "temperature": 0.3, "maxTokens": 500},
        "messages": [
            {"role": "system", "text": "Верни только JSON массив из 3-5 коротких фактов."},
            {"role": "user", "text": f"Факты о месте: {place_name}"},
        ],
    }
    headers = {"Authorization": f"Api-Key {settings.yandex_gpt_api_key}"}
    response = with_retries(
        lambda: requests.post(endpoint, headers=headers, json=payload, timeout=30),
        operation="yandex.gpt.generate_facts",
    )
    response.raise_for_status()
    data = response.json()
    text = data["result"]["alternatives"][0]["message"]["text"]
    parsed = json.loads(text)
    return [str(item) for item in parsed[:5]]
