from __future__ import annotations

import csv
import io
import json
from pathlib import Path
from typing import Any

REQUIRED_COLUMNS = ("nota", "cnpj", "sku", "quantidade", "valor")
FIRST_WEIGHTS = (5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2)
SECOND_WEIGHTS = (6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2)

def only_digits(value:str) -> str:
    return "".join(character for character in value if character.isdigit())

def _check_digit(numbers: str, weights: tuple[int,...]) -> str:
    total = sum(int(digit) * weight for digit, weight in zip(numbers,weights))
    remainder = total % 11
    if remainder < 2:
        return "0"
    return str(11 - remainder)

def is_valid_cnpj(value:str) -> bool:
    digits = only_digits(value)
    if len(digits) != 14:
        return False
    if digits == digits[0] * 14:
        return False
    first = _check_digit(digits[:12], FIRST_WEIGHTS)
    second = _check_digit(digits[:12], SECOND_WEIGHTS)
    return digits[-2:] == first + second

def _read_row(raw:str) -> tuple[list[str], list[dict[str,str]]]:
    # Faz do arquivo csv conforme o caminho definido no parâmetro "raw" e retorna um dicionário e seus atributos
    reader = csv.DictReader(io.StringIO(raw))
    if not reader.fieldnames:
        raise ValueError("Cabeçalho ausente")
    # Retira os espaços vazios e deixa todas palavras do cabelho em letra minuscula
    fieldnames = [name.strip().lower() for name in reader.fieldnames]
    rows: list[dict[str,str]] = []
    for raw_row in reader:
        # Verifica se a linha está sem valores informados
        if all(not (value or "").strip() for value in raw_row.values()):
            # Pula para a próxima linha / iteração
            continue
        mapped: dict[str,str] = {}
        for original, value in raw_row.items():
            if original is None:
                continue
            mapped[original.strip().lower()] = (value or "").strip()        
        rows.append(mapped)
    return fieldnames, rows

def validate_invoices(raw:str) -> dict[str, Any]:
    fieldnames, rows = _read_row(raw)
    # Verifica se há algum há alguma coluna obrigatória do REQUIRED_COLUMNS que não está no fieldnames
    missing = [column for column in REQUIRED_COLUMNS if column not in fieldnames]
    details: list[dict[str, str]] = []
    accepted: list[dict[str, str]] = []
    counts = {"coluna_ausente": 0, "quantidade_negativa": 0, "cnpj_invalido": 0}

    if missing:
        counts["coluna_ausente"] = max(len(rows), 1)
        details.append(
            {
                "regra":"coluna",
                "nota":"",
                "descricao":"Colunas obrigatórias ausentes: " + ", ".join(missing)
            }
        )
        return _report(rows, accepted, counts, details)

    for row in rows:
        reasons: list[str] = []
        # Armazena na variavel "quantity_text" o valor da chave "quantidade", caso não tenha nenhum valor informado é retornado vazio.
        quantity_text = row.get("quantidade", "")
        try:
            quantity = int(quantity_text)
        except ValueError:
            quantity = None
        if quantity is None or quantity < 0:
            reasons.append("quantidade_negativa")
        if not is_valid_cnpj(row.get("cnpj", "")):
            reasons.append("cnpj_incorreto")
        if not row.get("nota") or not row.get("sku") or not row.get("valor"):
            reasons.append("coluna_ausente")
        if reasons:
            for reason in reasons:
                # Pra cada vez que uma "reason" aparecer, será adicionado 1 na contagem dessa "reason"
                counts[reason] += 1
                details.append(
                    {
                        "regra": reason,
                        "nota":  row.get("nota", ""),
                        "descricao": f"Nota {row.get('nota', '')} recusada por {reason}."
                    }
                )
        accepted.append(
            {
                "nota":row["nota"],
                "cnpj": only_digits(row["cnpj"]),
                "sku": row["sku"],
                "quantidade": str(quantity),
                "valor": row["valor"].replace(",", ".")
            }
        )
        return _report(rows, accepted, counts, details)



def _report(
    rows: list[dict[str, str]],
    accepted: list[dict[str, str]],
    counts: dict[str, int],
    details: list[dict[str, str]],
) -> dict[str, Any]:
    return {
        "lidas": len(rows),
        "aceitas": len(accepted),
        "rejeitadas": len(rows) - len(accepted) if counts["coluna_ausente"] == 0 or accepted else len(rows),
        "rejeicoes_por_regra": counts,
        "detalhes": details,
        "aceitas_linhas": accepted,
    }


def write_report(path: Path, report: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    public = {key: value for key, value in report.items() if key != "aceitas_linhas"}
    path.write_text(json.dumps(public, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_accepted_csv(path: Path, rows: list[dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(REQUIRED_COLUMNS))
        writer.writeheader()
        writer.writerows(rows)


