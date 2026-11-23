#!/usr/bin/env python3
"""Run deterministic reduced research benchmarks. Python standard library only.

These checks validate the supplied reduced models, not the original papers.
Run from any directory: python3 practices/run_all.py [--discipline M01].
"""
import argparse
import hashlib
import importlib.util
import json
import platform
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def validate_result(result):
    for field in ("parameters", "metrics", "checks"):
        if not isinstance(result.get(field), dict) or not result[field]:
            raise ValueError(f"{field} must be a nonempty object")
    if len(result["checks"]) < 2 or any(type(v) is not bool for v in result["checks"].values()):
        raise ValueError("At least two computed boolean checks required")
    if not isinstance(result.get("limitations"), str) or not result["limitations"].strip():
        raise ValueError("Model limitations are required")
    # Reject NaN/Infinity rather than silently publishing unreadable metrics.
    json.dumps(result, allow_nan=False)
    return result


def execute(discipline_id, seed):
    path = ROOT / "practices" / "modules" / f"{discipline_id}.py"
    source_hash = sha256(path)
    spec = importlib.util.spec_from_file_location(f"research_{discipline_id}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    first = validate_result(module.run(seed=seed))
    second = validate_result(module.run(seed=seed))
    if first != second:
        raise ValueError(f"{discipline_id}: same seed gave different outputs")
    if sha256(path) != source_hash:
        raise ValueError(f"{discipline_id}: source changed during execution")
    checks = first["checks"]
    return {
        "disciplineId": discipline_id,
        "artifact": path.relative_to(ROOT).as_posix(),
        "sha256": source_hash,
        "seed": seed,
        "executionKind": "reduced-model-benchmark",
        "status": "passed" if all(checks.values()) else "failed",
        "repeatIdentical": True,
        **first,
    }


def main():
    runner_hash = sha256(Path(__file__))
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--discipline", help="Run a single discipline, e.g. M01")
    parser.add_argument("--seed", type=int, default=20261122)
    parser.add_argument("--output", type=Path, help="Optional report destination")
    args = parser.parse_args()
    ids = [d["id"] for d in json.loads((ROOT / "data/disciplines.json").read_text())]
    if args.discipline and args.discipline not in ids:
        parser.error("Unknown discipline ID")
    selected = [args.discipline] if args.discipline else ids
    records = []
    for discipline_id in selected:
        try:
            record = execute(discipline_id, args.seed)
        except Exception as error:
            record = {"disciplineId": discipline_id, "status": "failed", "error": str(error)}
        records.append(record)
        print(f"{discipline_id}: {record['status']} ({len(record.get('checks', {}))} checks)", flush=True)
    if sha256(Path(__file__)) != runner_hash:
        raise RuntimeError("Runner changed during execution; rerun required")
    report = {
        "schemaVersion": 1,
        "scope": "Reduced model benchmarks only; original paper results are not reproduced.",
        "executedAt": datetime.now(timezone.utc).isoformat(),
        "environment": {"python": platform.python_version(), "platform": platform.platform(), "dependencies": "Python standard library only"},
        "runnerSha256": runner_hash,
        "seed": args.seed,
        "total": len(records),
        "passed": sum(r["status"] == "passed" for r in records),
        "records": records,
    }
    target = args.output or (ROOT / "reports" / (f"practice-{args.discipline}.json" if args.discipline else "practice-results.json"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
    print(f"Report: {target}\nPassed: {report['passed']} / {report['total']}")
    return 0 if report["passed"] == report["total"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
