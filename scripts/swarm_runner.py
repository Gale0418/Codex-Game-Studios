#!/usr/bin/env python3
"""Bounded seeded local-adapter runner. Standard library only; not a sandbox."""
from __future__ import annotations

import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import random
import subprocess
import sys
import time


def dump(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2,
                               allow_nan=False) + "\n", encoding="utf-8")


def unique_fields(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("duplicate JSON field")
    return obj


def load(text):
    try:
        obj = json.loads(text, object_pairs_hook=unique_fields)
        # 也檢查巢狀溢位及無法寫入 UTF-8 證據檔的孤立代理碼。
        json.dumps(obj, allow_nan=False, ensure_ascii=False).encode("utf-8")
        return obj
    except RecursionError as exc:
        raise ValueError("JSON nesting too deep") from exc


def bounded(low, high):
    def parse(value):
        num = int(value)
        if not low <= num <= high:
            raise argparse.ArgumentTypeError(f"expected {low}..{high}")
        return num
    return parse


def validate_case(case):
    if not isinstance(case, dict):
        raise ValueError("case must be an object")
    if type(case.get("seed")) is not int or type(case.get("case_id")) is not int:
        raise ValueError("case_id and seed must be integers")
    if not isinstance(case.get("policy"), str) or not case["policy"].strip():
        raise ValueError("policy must be a nonempty string")
    if not isinstance(case.get("actions"), list) or not case["actions"]:
        raise ValueError("replay requires a nonempty action trace")
    return case


def classify(output, required, case):
    obj = load(output)
    if not isinstance(obj, dict) or not isinstance(obj.get("checks"), dict):
        raise ValueError("adapter must return a JSON object with checks")
    checks = obj["checks"]
    if not checks or any(type(v) is not bool for v in checks.values()):
        raise ValueError("checks must be nonempty, with JSON booleans")
    if set(required) - checks.keys():
        raise ValueError("missing required checks: " + ", ".join(sorted(set(required) - checks.keys())))
    if not isinstance(obj.get("actions"), list) or not obj["actions"]:
        raise ValueError("adapter must report a nonempty executed action trace")
    if "actions" in case:
        # Python 會讓 True == 1。重播只忽略物件欄位順序，保留值的型別與動作順序。
        if json.dumps(obj["actions"], sort_keys=True) != json.dumps(case["actions"], sort_keys=True):
            raise ValueError("adapter did not execute the supplied replay trace exactly")
    failed = sorted(k for k, v in checks.items() if not v)
    return obj, failed


def cap_logs(paths, budget):
    """Keep the stdout prefix first, then stderr, after the adapter has stopped."""
    truncated = False
    for path in paths:
        size = path.stat().st_size
        if size > budget:
            with path.open("r+b") as handle:
                handle.truncate(budget)
            truncated = True
        budget = max(0, budget - size)
    return truncated


def run_case(i, case, args, deadline):
    stem = f"{i:06d}"
    start = time.monotonic()
    if start >= deadline:
        return {"status": "not_run", "case_id": case["case_id"], "seed": case["seed"]}
    dump(args.out / "cases" / (stem + ".json"), case)
    stdout_path = args.out / "logs" / (stem + ".stdout")
    stderr_path = args.out / "logs" / (stem + ".stderr")
    result = {"case_id": case["case_id"], "seed": case["seed"],
              "policy": case["policy"], "status": "error",
              "case": f"cases/{stem}.json",
              "stdout": f"logs/{stem}.stdout", "stderr": f"logs/{stem}.stderr"}
    process = None
    try:
        limit = min(deadline, start + args.timeout)
        if time.monotonic() >= limit:
            result.update(status="not_run", reason="deadline reached before launch")
            return result
        # Redirect to disk, not unbounded in-memory pipes. Poll and terminate an
        # oversized/overlong direct child; descendant isolation belongs to caller.
        request_path = args.out / "cases" / (stem + ".json")
        with request_path.open("rb") as stdin, stdout_path.open("wb") as stdout, stderr_path.open("wb") as stderr:
            process = subprocess.Popen(args.adapter, stdin=stdin, stdout=stdout,
                                       stderr=stderr, shell=False)
            while True:
                remaining = limit - time.monotonic()
                if remaining <= 0:
                    result.update(status="timeout", reason="case or campaign deadline")
                    break
                try:
                    code = process.wait(timeout=min(0.02, remaining))
                except subprocess.TimeoutExpired:
                    if stdout_path.stat().st_size + stderr_path.stat().st_size > args.max_output_bytes:
                        result.update(status="error", reason="adapter output limit exceeded")
                        break
                    continue
                if code == 0:
                    result["status"] = "parse"
                else:
                    result.update(status="error", reason="adapter exited nonzero")
                break
            if process.poll() is None:
                process.kill()
                process.wait()
            result["exit_code"] = process.returncode
        if cap_logs((stdout_path, stderr_path), args.max_output_bytes):
            result.update(status="error", reason="adapter output limit exceeded", output_truncated=True)
        if result["status"] == "parse":
            obj, failed = classify(stdout_path.read_text(encoding="utf-8"), args.check, case)
            result.update(status="fail" if failed else "pass", failed_checks=failed,
                          adapter_result=obj)
            replay = dict(case, actions=obj["actions"])
            dump(args.out / "replay" / (stem + ".json"), replay)
            result["replay"] = f"replay/{stem}.json"
    except (OSError, ValueError, UnicodeError) as exc:
        result.update(status="error", reason=str(exc))
    finally:
        if process is not None and process.poll() is None:
            process.kill()
            process.wait()
        result["elapsed_seconds"] = round(time.monotonic() - start, 6)
        dump(args.out / "results" / (stem + ".json"), result)
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="mode", required=True)
    for name in ("run", "replay"):
        p = sub.add_parser(name)
        p.add_argument("--out", type=Path, required=True, help="new evidence directory; never overwrite")
        p.add_argument("--check", action="append", required=True, help="required assertion ID; repeat")
        p.add_argument("--timeout", type=bounded(1, 3600), default=10)
        p.add_argument("--max-seconds", type=bounded(1, 86400), default=600)
        p.add_argument("--max-output-bytes", type=bounded(1024, 16*1024*1024), default=65536)
        if name == "run":
            p.add_argument("--cases", type=bounded(1, 10000), default=100)
            p.add_argument("--jobs", type=bounded(1, 32), default=1)
            p.add_argument("--seed", type=int, default=42)
            p.add_argument("--policy", action="append", help="policy name; repeat")
        else:
            p.add_argument("--case", type=Path, required=True)
        p.add_argument("adapter", nargs=argparse.REMAINDER, help="-- trusted local command and arguments")
    args = parser.parse_args(argv)
    if args.adapter and args.adapter[0] == "--":
        args.adapter = args.adapter[1:]
    if not args.adapter or len(set(args.check)) != len(args.check) or any(not x.strip() for x in args.check):
        parser.error("provide a trusted local adapter and distinct nonempty check IDs")
    if args.mode == "run":
        rng = random.Random(args.seed)
        policies = args.policy or ["random"]
        if any(not p.strip() for p in policies):
            parser.error("policy must be nonempty")
        cases = [{"case_id": i, "seed": rng.getrandbits(53),
                  "policy": policies[i % len(policies)]} for i in range(args.cases)]
        jobs = args.jobs
    else:
        try:
            cases = [validate_case(load(args.case.read_text(encoding="utf-8")))]
        except (OSError, ValueError) as exc:
            parser.error(str(exc))
        jobs = 1
    try:
        args.out.mkdir(parents=True, exist_ok=False)
        for name in ("cases", "logs", "results", "replay"):
            (args.out / name).mkdir()
    except OSError as exc:
        parser.error(str(exc))
    dump(args.out / "manifest.json", {"schema": 1, "mode": args.mode,
         "requested": len(cases), "jobs": jobs, "timeout": args.timeout,
         "max_seconds": args.max_seconds, "max_output_bytes": args.max_output_bytes,
         "master_seed": getattr(args, "seed", None), "required_checks": args.check,
         "adapter": args.adapter, "cwd": str(Path.cwd()), "python": sys.version,
         "note": "Local adapter results are observations, not proofs or human play."})
    start = time.monotonic()
    deadline = start + args.max_seconds
    def execute(pair):
        # 逐案落盤後只保留摘要。大型 action trace 不應隨案例數累積在記憶體裡。
        result = run_case(*pair, args, deadline)
        return {k: result[k] for k in ("case_id", "seed", "status", "case", "replay") if k in result}

    counts = Counter()
    failures = []
    with ThreadPoolExecutor(max_workers=jobs) as executor:
        for result in executor.map(execute, enumerate(cases)):
            counts[result["status"]] += 1
            if result["status"] != "pass":
                failures.append(result)
    summary = {"requested": len(cases), "counts": {k: counts[k] for k in
               ("pass", "fail", "error", "timeout", "not_run")},
               "elapsed_seconds": round(time.monotonic() - start, 6),
               "failures": failures,
               "verdict": "PASS" if counts["pass"] == len(cases) else "NOT_PASS"}
    dump(args.out / "summary.json", summary)
    print(json.dumps(summary, ensure_ascii=False))
    return 0 if summary["verdict"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
