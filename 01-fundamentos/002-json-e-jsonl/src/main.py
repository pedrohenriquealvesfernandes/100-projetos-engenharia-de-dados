from __future__ import annotations

import argparse
import json
import logging
import sys
from pathlib import Path

from event_normalizer import (
    atomic_write_text,
    build_summary,
    canonicalize,
    detect_source_kind,
    load_events,
    to_jsonl,
)

logger = logging.getLogger("eventos_json")

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Lê eventos em array JSON ou JSON Lines e grava um JSONL canônico."
    )
    parser.add_argument("--entrada", required=True, help="Arquivo JSON ou JSONL de origem")
    parser.add_argument("--saida", required=True, help="JSONL canônico de destino")
    parser.add_argument("--resumo", required=True, help="Resumo JSON da carga")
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
        raw = source.read_text(encoding="utf-8")
        kind = detect_source_kind(raw)
        accepted, rejected = canonicalize(load_events(raw))
        if not accepted and rejected:
            raise ValueError("Nenhum evento aceito. Há recusa por id ou campo obrigatório.")
        summary = build_summary(accepted, rejected, kind)
        atomic_write_text(Path(args.saida), to_jsonl(accepted))
        atomic_write_text(
            Path(args.resumo),
            json.dumps(summary, ensure_ascii=False, indent=2) + "\n"
        )    
    except (OSError, UnicodeError, ValueError, json.JSONDecodeError) as exc:
        logger.error("Falha ao normalizar eventos: %s", exc)
        # !!!
        print(f"Erro: {exc}", file=sys.stderr)
        return 1
    logger.info(
        "Eventos normalizados formato=%s aceitos=%s recusados=%s",
        summary["formato_origem"],
        summary["aceitos"],
        summary["recusados"],
    )

    if rejected:
        print(
            f"Carga parcial. Aceitos: {summary['aceitos']}. Recusados: {summary['recusados']}.",
            file=sys.stderr,
        )
        return 1
    print(f"JSONL canônico gravado com {summary['aceitos']} eventos.")
    return 0
    
    
if __name__ == "__main__":
    raise SystemExit(main())
    
    