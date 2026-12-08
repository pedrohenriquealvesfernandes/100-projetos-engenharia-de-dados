from __future__ import annotations

import json
from pathlib import Path

from event_normalizer import atomic_write_text, canonicalize, load_events, rejection_reason
from main import main

ROOT = Path(__file__).resolve().parents[1]


def _event(event_id: str, name: str = "produto_visto") -> dict[str, str]:
    return {
        "event_id": event_id,
        "occurred_at": "2024-07-01T14:32:00-03:00",
        "user_id": "usr-1001",
        "name": name,
    }


def test_array_json_e_jsonl_geram_o_mesmo_canonico(tmp_path: Path) -> None:
    events = [_event("evt-01", "produto_visto"), _event("evt-02", "pedido_iniciado")]
    array_path = ROOT / "data" / "eventos.json"
    jsonl_path = ROOT / "data" / "eventos.jsonl"
    from_array, rejected_array = canonicalize(load_events(array_path.read_text(encoding="utf-8")))
    from_jsonl, rejected_jsonl = canonicalize(load_events(jsonl_path.read_text(encoding="utf-8")))
    assert rejected_array == []
    assert rejected_jsonl == []
    assert from_array == from_jsonl
    assert [item["event_id"] for item in from_array] == ["evt-01", "evt-02"]

    destination = tmp_path / "canonico.jsonl"
    code = main(
        [
            "--entrada",
            str(array_path),
            "--saida",
            str(destination),
            "--resumo",
            str(tmp_path / "resumo.json"),
        ]
    )
    assert code == 0
    written = [json.loads(line) for line in destination.read_text(encoding="utf-8").splitlines()]
    assert written == from_array
    assert list(tmp_path.glob("*.tmp")) == []


def test_recusa_evento_sem_id(tmp_path: Path) -> None:
    payload = [
        _event("evt-09"),
        {"occurred_at": "2024-07-02T09:00:00-03:00", "user_id": "usr-9", "name": "clique"},
    ]
    source = tmp_path / "misturado.json"
    source.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
    accepted, rejected = canonicalize(load_events(source.read_text(encoding="utf-8")))
    assert [item["event_id"] for item in accepted] == ["evt-09"]
    assert rejected[0]["motivo"] == "evento sem id"
    assert rejection_reason({"event_id": "  ", "occurred_at": "x", "user_id": "y", "name": "z"}) == "evento sem id"

    destination = tmp_path / "saida.jsonl"
    code = main(
        ["--entrada", str(source), "--saida", str(destination), "--resumo", str(tmp_path / "resumo.json")]
    )
    assert code == 1
    kept = [json.loads(line) for line in destination.read_text(encoding="utf-8").splitlines()]
    assert kept[0]["event_id"] == "evt-09"
    assert "clique" not in destination.read_text(encoding="utf-8")


def test_escrita_atomica_substitui_arquivo(tmp_path: Path) -> None:
    target = tmp_path / "eventos.jsonl"
    target.write_text("antigo\n", encoding="utf-8")
    atomic_write_text(target, "{\"event_id\": \"evt-01\"}\n")
    assert target.read_text(encoding="utf-8") == "{\"event_id\": \"evt-01\"}\n"
    assert list(tmp_path.glob("*.tmp")) == []
