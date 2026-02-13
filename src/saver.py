# -*- coding: utf-8 -*-
"""Salva resultados em JSON e CSV."""

import csv
import json
from datetime import datetime
from pathlib import Path
from typing import Any


def salvar_json(resultados: list[dict[str, Any]], output_dir: Path) -> Path:
    """Salva lista de resultados em JSON."""
    output_dir = Path(output_dir)
    output_dir.mkdir(exist_ok=True)
    path = output_dir / f"resultados_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    path.write_text(json.dumps(resultados, ensure_ascii=False, indent=2))
    return path


def salvar_csv(resultados: list[dict[str, Any]], output_dir: Path) -> Path:
    """Salva resultados em CSV (campos principais)."""
    output_dir = Path(output_dir)
    output_dir.mkdir(exist_ok=True)
    path = output_dir / f"resultados_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    if not resultados:
        path.write_text("timestamp,status\n")
        return path
    keys = list(resultados[0].keys())
    keys = [k for k in keys if k != "raw" and k != "headers"]
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=keys, extrasaction="ignore")
        w.writeheader()
        for r in resultados:
            row = {k: r.get(k, "") for k in keys}
            w.writerow(row)
    return path
