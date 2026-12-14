#!/usr/bin/env python3
"""Добавляет WER каждой записи к сохранённым результатам без запуска моделей."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from benchmark.normalize import NORMALIZER_VERSION, score  # noqa: E402
from benchmark.schema import PredictionRecord, RunDescriptor  # noqa: E402


def write_metrics(run_dir: Path) -> Path:
    descriptor = RunDescriptor(**json.loads((run_dir / "manifest.json").read_text(encoding="utf-8")))
    if descriptor.normalizer_version != NORMALIZER_VERSION:
        raise ValueError(f"Версия нормализатора в {run_dir} не совпадает с текущей")
    records = [PredictionRecord(**json.loads(line)) for line in (run_dir / "predictions.jsonl").read_text(encoding="utf-8").splitlines() if line]
    if any(record.language != descriptor.language for record in records):
        raise ValueError(f"Язык записи в {run_dir} не совпадает с манифестом")
    output = run_dir / "predictions_metrics.jsonl"
    with output.open("w", encoding="utf-8") as handle:
        for row_number, record in enumerate(records, start=1):
            result = score([record.reference], [record.hypothesis], record.language)
            row = {
                **record.to_dict(),
                "row_number": row_number,
                "word_errors": result.word_errors,
                "word_reference_length": result.word_reference_length,
                "wer": result.wer,
            }
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")
    return output


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-dir", type=Path, action="append", required=True)
    args = parser.parse_args()
    for run_dir in args.run_dir:
        print(write_metrics(run_dir))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
