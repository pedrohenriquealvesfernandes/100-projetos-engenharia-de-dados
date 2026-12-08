import json
import os
import tempfile
from pathlib import Path
from typing import Any

REQUIRED_FIELDS = ("event_id", "occurred_at", "user_id", "name")

def load_events(raw:str) -> list[dict[str | Any]]:
    text = raw.strip()
    if not text:
        raise ValueError("Arquivo de eventos vazio.")
    # Verifica se o arquivo passado de parâmetro é um arquivo json (inicia com "[")
    if text.startswith("["):
        # Converte o arquivo que foi "text" em um dicionário
        parsed = json.loads(text)
        # Confirma se o arquivo passado de parâmetro é de fato uma lista e não apenas inicia com "["
        if not isinstance(parsed, list):
            raise ValueError("O JSON deve ser uma lista de eventos.")

        events: list[dict[str, Any]] = []

        for item in parsed:
            if not isinstance(item, dict):
                raise ValueError("Cada item do Array JSON deve ser um objeto.")
            events.append(item)
        return events

data = (Path(__file__).parent) + 'data/eventos.json'

print(type(data))

