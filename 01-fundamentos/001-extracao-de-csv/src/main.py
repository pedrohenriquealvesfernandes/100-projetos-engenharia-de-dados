import logging
import argparse
import sys
from pathlib import Path
from csv_extraction import extrair_vendas, write_clean_csv, write_summary

logger = logging.getLogger("extracao_csv")

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Detecta encoding e delimitador de um CSV de vendas e grava a versão limpa."
    )
    parser.add_argument("--entrada", required=True, help="Caminho do CSV exportado")
    parser.add_argument("--saida", required=True, help="Caminho do CSV limpo")
    parser.add_argument("--resumo", required=True, help="Caminho do resumo JSON")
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
        rows, summary = extrair_vendas(source.read_bytes())
        write_clean_csv(Path(args.saida), rows)
        write_summary(Path(args.resumo), summary)
    except (OSError, UnicodeError, ValueError) as exc:
        logger.error("Falha na extração: %s", exc)
        print(f"Erro: {exc}", file=sys.stderr)
        return 1
    logger.info(
        "Extração concluída lidas=%s rejeitadas=%s soma=%s",
        summary["lidas"],
        summary["rejeitadas"],
        summary["soma"],
    )
    print(
        "Arquivo limpo gravado. "
        f"Lidas: {summary['lidas']}. "
        f"Rejeitadas: {summary['rejeitadas']}. "
        f"Soma: {summary['soma']:.2f}."
    )
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

