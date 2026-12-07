from __future__ import annotations

import json
from pathlib import Path

import pytest

from csv_extractor_modelo import extract_sales
from main_modelo import main

ROOT = Path(__file__).resolve().parents[1]
SAMPLE = ROOT / "data" / "vendas_ponto_virgula.csv"


def test_ponto_e_virgula_e_soma() -> None:
    raw = (
        "data;loja;sku;quantidade;valor\n"
        "2024-03-01;Loja São Paulo;SKU-CAFE;2;10,50\n"
        "2024-03-01;Loja Recife;SKU-PAO;1;4,50\n"
    ).encode("latin-1")
    rows, summary = extract_sales(raw)
    assert summary["delimitador"] == ";"
    assert summary["encoding"] == "latin-1"
    assert summary["lidas"] == 2
    assert summary["rejeitadas"] == 0
    assert summary["soma"] == 15.0
    assert rows[0]["loja"] == "Loja São Paulo"
    assert rows[0]["valor"] == "10.50"


def test_bom_e_linha_invalida() -> None:
    text = (
        "data,loja,sku,quantidade,valor\n"
        "2024-04-02,Loja Centro,SKU-100,3,20.00\n"
        "ontem,Loja Centro,SKU-100,abc,20.00\n"
        "2024-04-02,Loja Norte,SKU-200,1,5.25\n"
    )
    raw = text.encode("utf-8-sig")
    assert raw.startswith(b"\xef\xbb\xbf")
    rows, summary = extract_sales(raw)
    assert summary["delimitador"] == ","
    assert summary["encoding"] == "utf-8"
    assert summary["lidas"] == 3
    assert summary["rejeitadas"] == 1
    assert summary["aceitas"] == 2
    assert summary["soma"] == 25.25
    assert [row["sku"] for row in rows] == ["SKU-100", "SKU-200"]


def test_amostra_versionada_e_cli(tmp_path: Path) -> None:
    rows, summary = extract_sales(SAMPLE.read_bytes())
    assert summary["delimitador"] == ";"
    assert summary["rejeitadas"] == 1
    assert summary["soma"] == pytest.approx(40.4)
    destination = tmp_path / "limpo.csv"
    report = tmp_path / "resumo.json"
    code = main(
        ["--entrada", str(SAMPLE), "--saida", str(destination), "--resumo", str(report)]
    )
    assert code == 0
    saved = json.loads(report.read_text(encoding="utf-8"))
    assert saved["soma"] == summary["soma"]
    assert "data,loja,sku,quantidade,valor" in destination.read_text(encoding="utf-8")


def test_arquivo_ausente(tmp_path: Path) -> None:
    code = main(
        [
            "--entrada",
            str(tmp_path / "nao-existe.csv"),
            "--saida",
            str(tmp_path / "limpo.csv"),
            "--resumo",
            str(tmp_path / "resumo.json"),
        ]
    )
    assert code == 1
