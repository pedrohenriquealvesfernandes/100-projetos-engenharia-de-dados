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
    # Verifica se o arquivo passado de parâmetro é um arquivo JSON (inicia com "[")
    if text.startswith("["):
        # Converte o arquivo que foi "text" em um objeto/dicionário
        parsed = json.loads(text)
        # Confirma se o arquivo passado de parâmetro é de fato uma lista e não apenas inicia com "["
        if not isinstance(parsed, list):
            raise ValueError("O JSON deve ser uma lista de eventos.")
        events: list[dict[str, Any]] = []
        for item in parsed:
            # Confirmação para verificar se cada item dentro da lista "parsed" é de fato um objeto/dicionário
            if not isinstance(item, dict):
                raise ValueError("Cada item do Array JSON deve ser um objeto.")
            # Adiciona dentro da lista "events" os objetos
            events.append(item)
        return events

    events = []

    # Verifica o número da linha e a linha do arquivo JSONL
    for line_number, line in enumerate(raw.splitlines(), start=1):
        stripped = line.strip()
        if not stripped:
            continue
        item = json.loads(stripped)
        if not isinstance(item, dict):
            raise ValueError(f"Linha {line_number} não é um objeto JSON.")
        events.append(item)

    if not events:
        raise ValueError("Nenhum evento encontrado.")

    return events

def rejection_reason(event: dict[str, Any]) -> str | None:
    # Puxa a chave "event_id" 
    event_id = event.get("event_id")
    if event_id is None or str(event_id).strip() == "":
        return "evento sem id"
    # Verifica se há algum campo obrigatório que não foi informado no objeto
    for field in REQUIRED_FIELDS:
        value = event.get(field)
        if value is None or str(value).strip() == "":
            return f"campo ausente {field}"
    return None

def canonicalize(events: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    accepted: list[dict[str, Any]] = []
    rejected: list[dict[str, Any]] = []
    for event in events:
        reason = rejection_reason(event)
        if reason:
            rejected.append({"motivo": reason, "evento": event})
            continue
        accepted.append(
            {
                "event_id": str(event["event_id"]).strip(),
                "occurred_at": str(event["occurred_at"]).strip(),
                "user_id": str(event["user_id"]).strip(),
                "name": str(event["name"]).strip(),
            }
        )

    return accepted, rejected

def to_jsonl(events: list[list[dict[str, str]]]) -> str:
    # Formatando os objetos da lista passada como parâmetro em formato JSONL (pulando linha e ordenando em ordem crescente pelas chaves dos eventos)
    return "".join(json.dumps(event, ensure_ascii=False, sort_keys=True) + "\n" for event in events)

def atomic_write_text(path: Path, content: str) -> None:
    pass

def build_summary(accepted: list[dict[str, str]], rejected: list[dict[str, Any]], source_kind: str) -> dict[str, Any]:
    return {
         "formato_origem": source_kind,
         "lidos": len(accepted) + len(rejected),
         "aceitos": len(accepted),
         "recusados": len(rejected),
         "motivos": sorted({item["motivo"] for item in rejected}),
    }

def detect_source_kind(raw: str) -> str:
    return "json" if raw.strip().startswith("[") else "jsonl"


    

data = Path("C:/Users/Pedro/Desktop/ESTUDOS/ANALISE_ENGENHARIA_DADOS/PROJETOS/100-projetos-engenharia-de-dados/01-fundamentos/002-json-e-jsonl/data/eventos.json")
teste = load_events(data.read_text())
print(to_jsonl(teste))

