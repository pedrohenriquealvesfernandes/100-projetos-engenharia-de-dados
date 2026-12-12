from __future__ import annotations

from pathlib import Path

from invoice_validator import is_valid_cnpj, validate_invoices
from main import main

ROOT = Path(__file__).resolve().parents[1]
VALID_CNPJ = "11.222.333/0001-81"


def test_cnpj_conhecido_e_arquivo_valido() -> None:
    assert is_valid_cnpj(VALID_CNPJ)
    assert is_valid_cnpj("11222333000181")
    assert not is_valid_cnpj("11.222.333/0001-99")
    assert not is_valid_cnpj("11.111.111/1111-11")
    report = validate_invoices((ROOT / "data" / "notas_validas.csv").read_text(encoding="utf-8"))
    assert report["aceitas"] == 2
    assert report["rejeitadas"] == 0
    assert report["rejeicoes_por_regra"]["cnpj_invalido"] == 0


def test_coluna_ausente() -> None:
    raw = "nota,sku,quantidade,valor\nNF-1,SKU-1,2,10.00\n"
    report = validate_invoices(raw)
    assert report["aceitas"] == 0
    assert report["rejeicoes_por_regra"]["coluna_ausente"] == 1
    assert report["detalhes"][0]["regra"] == "coluna_ausente"


def test_cnpj_invalido_e_quantidade_negativa(tmp_path: Path) -> None:
    source = ROOT / "data" / "notas_com_erro.csv"
    report = validate_invoices(source.read_text(encoding="utf-8"))
    assert report["rejeicoes_por_regra"]["cnpj_invalido"] == 1
    assert report["rejeicoes_por_regra"]["quantidade_negativa"] == 1
    assert report["aceitas"] == 1
    assert report["aceitas_linhas"][0]["nota"] == "NF-100"

    code = main(
        [
            "--entrada",
            str(source),
            "--aceitas",
            str(tmp_path / "aceitas.csv"),
            "--relatorio",
            str(tmp_path / "relatorio.json"),
        ]
    )
    assert code == 1
