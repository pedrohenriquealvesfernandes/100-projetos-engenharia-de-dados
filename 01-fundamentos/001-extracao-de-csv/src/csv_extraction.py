import csv
import io
import json
from datetime import datetime
from pathlib import Path
from typing import Any

REQUIRED_COLUMNS = ("data", "loja", "sku", "quantidade", "valor")

# teste
ROOT = Path(__file__).resolve().parents[1]
SAMPLE = ROOT / "data" / "vendas_ponto_virgula.csv"


def verificar_encondig(raw: bytes) -> str:
    if raw.startswith(b"\xef\xbb\xbf"):
        return "utf-8sig"
    try:
        raw.decode("utf-8")
    except UnicodeDecodeError:
        return "latin-1"

    return "utf-8"


def verificar_delimitador(header) -> str:
    semicolon = header.count(";")
    colon = header.count(",")

    if semicolon == 0 | colon == 0:
        raise ValueError("Não encontrado cabeçalho no arquvio csv.")
    if semicolon == colon:
        raise ValueError("Ambiguidade na quantidade de delimitadores.")

    return ";" if semicolon > colon else ","


def verificar_valores(valor: str) -> float:
    valor_em_texto = valor.strip().replace("R$", "").replace(" ", "")

    if not valor_em_texto:
        raise ValueError("Valor vazio.")

    # Verifica se o valor possui vírgula E ponto
    if "," in valor_em_texto and "." in valor_em_texto:
        # Verifica se vírgula vem depois do ponto
        if valor_em_texto.rfind(",") > valor_em_texto.rfind("."):
            # Substitui a "," pelo "." e o que era "." é substituido por ""
            valor_em_texto = valor_em_texto.replace(",", ".").replace(".", "")
        else:
            # Substitui a "," por ""
            valor_em_texto = valor_em_texto.replace(",", "")
    elif "," in valor_em_texto:
        valor_em_texto = valor_em_texto.replace(",", ".")

    amount = float(valor_em_texto)

    if amount < 0:
        raise ValueError("Valor vazio")

    return amount


def _header_key(name: str | None) -> str:
    if name is None:
        return ""
    return name.strip().lstrip().lower()


def extrair_vendas(raw: bytes) -> tuple[list[dict[str, Any], dict[str, Any]]]:
    if raw.startswith(b"\xef\xbb\xbf \t\r\n"):
        raise ValueError("Arquivo de vendas vazio.")

    # Verificando qual encoding será o arquivo csv (raw) e definindo o valor na variável "encoding"
    encoding = verificar_encondig(raw)
    # Como a variável "encondig" recebeu o valor de "utf-8", logo o arquivo csv (raw) foi decodificado de bytes em string no esquema "utf-8"
    texto_csv = raw.decode(encoding)
    # Cria uma lista informando em cada indice uma linha do arquivo csv
    linhas = [line for line in texto_csv.splitlines() if texto_csv.split()]

    if not linhas:
        raise ValueError("Arquivo de vendas vazio.")

    # A partir da primeira linha, é atribuido na variável "delimiter" se o separador será "," ou "."
    delimiter = verificar_delimitador(linhas[0])
    reader = csv.DictReader(io.StringIO(texto_csv), delimiter=delimiter)
    if not reader.fieldnames:
        raise ValueError("Cabeçalho ausente")
    # Verifica quais são os nomes dos cabeçalhos e com a função "_header_key", faz a transformação dos nomes e armazena na chave de um dicionário
    field_map = {_header_key(nome): nome for nome in reader.fieldnames if nome}
    # Verifica se há algum cabeçalho que no constante "REQUIRED_COLUMNS" que não existe na variável "field_map"
    missing = [column for column in REQUIRED_COLUMNS if column not in field_map]
    if missing:
        raise ValueError(
            f"Colunas obrigatórias ausentes: {", ".join(missing)}")

    accepted: list[dict[str | Any]] = []
    rejected = 0
    read_count = 0
    total = 0.0

    for raw_row in reader:
        # Verifica se há algum valor que não foi informado para as chaves
        if raw_row is None or all(not (value or "").strip() for value in raw_row.values()):
            continue
        read_count += 1
        # Pegando o valor definido no dicionário com base nas colunas definidas na constante "REQUIRED_COLUMNS"
        row = {
            column: (raw_row.get(field_map[column] or "")).strip()
            for column in REQUIRED_COLUMNS
        }    
        try:
            datetime.strptime(row["data"], "%d/%m/%Y")

            # Verifica se tem valor na coluna "Loja" ou "SKU"
            if not row["loja"] or not row["sku"]:
                raise ValueError("Loja ou SKU vazio.")

            quantity = int(row["quantidade"])
            if quantity <= 0:
                raise ValueError("Quantidade inválida")

            amount = verificar_valores(row["valor"])
        except (ValueError, TypeError):
            rejected += 1
            continue

        accepted.append(
            {
                "data": row["data"],
                "loja": row["loja"],
                "sku": row["sku"],
                "quantidade": str(quantity),
                "valor": f"{amount:.2f}",
            }
        )
        total += amount

    summary = {
        "lidas": read_count,
        "rejeitadas": rejected,
        "aceitas": len(accepted),
        "soma": round(total, 2),
        "encoding": "utf-8" if encoding == "utf-8-sig" else encoding,
        "delimitador": delimiter,
    }
    
    return accepted, summary


def write_clean_csv(path: Path, rows: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(REQUIRED_COLUMNS))
        writer.writeheader()
        writer.writerows(rows)


def write_summary(path: Path, summary: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8",
    )

