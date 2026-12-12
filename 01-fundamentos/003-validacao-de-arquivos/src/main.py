"""CLI de validação de arquivos de notas enviados por fornecedores."""

from __future__ import annotations

import argparse
import logging
import sys
from pathlib import Path

from invoice_validator import validate_invoices, write_accepted_csv, write_report

logger = logging.getLogger("validacao_notas")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Valida CSV de notas: colunas, quantidade e dígitos de CNPJ."
    )
    parser.add_argument("--entrada", required=True, help="CSV de notas do fornecedor")
    parser.add_argument("--aceitas", required=True, help="CSV somente com notas aceitas")
    parser.add_argument("--relatorio", required=True, help="JSON de rejeições por regra")
    parser.add_argument("--log-level", default="INFO", help="Nível de log")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    logging.basicConfig(
        level=getattr(logging, str(args.log_level).upper(), logging.INFO),
        format="%(levelname)s %(name)s %(message)s",
        stream=sys.stderr,
        force=True,
    )
    source = Path(args.entrada)
    try:
        if not source.is_file():
            raise FileNotFoundError(f"Arquivo de entrada não encontrado: {source}")
        report = validate_invoices(source.read_text(encoding="utf-8"))
        write_accepted_csv(Path(args.aceitas), report["aceitas_linhas"])
        write_report(Path(args.relatorio), report)
    except (OSError, UnicodeError, ValueError) as exc:
        logger.error("Falha na validação: %s", exc)
        print(f"Erro: {exc}", file=sys.stderr)
        return 1
    rejected = report["rejeitadas"]
    logger.info("Validação concluída aceitas=%s rejeitadas=%s", report["aceitas"], rejected)
    print(f"Aceitas: {report['aceitas']}. Rejeitadas: {rejected}.")
    if rejected:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
