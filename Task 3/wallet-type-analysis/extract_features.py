"""Compare confirmed Esplora records and extract transaction-level features."""

import argparse
import json
from collections import Counter
from pathlib import Path


def transaction_profile(record):
    status = record["status"]
    if status["confirmed"] is not True:
        raise ValueError("A confirmed mainnet transaction is required")
    inputs = record["vin"]
    outputs = record["vout"]
    if not inputs or not outputs or any(item["is_coinbase"] for item in inputs):
        raise ValueError("A spend with previous outputs is required")

    locktime = record["locktime"]
    if locktime == 0:
        locktime_kind = "zero"
    elif locktime < 500_000_000:
        locktime_kind = "block_height"
    else:
        locktime_kind = "timestamp"

    return {
        "block_height": status["block_height"],
        "version": record["version"],
        "locktime_kind": locktime_kind,
        "signals_opt_in_rbf": any(item["sequence"] < 0xFFFFFFFE for item in inputs),
        "input_count": len(inputs),
        "output_count": len(outputs),
        "input_script_types": dict(Counter(item["prevout"]["scriptpubkey_type"] for item in inputs)),
        "output_script_types": dict(Counter(item["scriptpubkey_type"] for item in outputs)),
        "inputs_with_witness": sum(bool(item.get("witness")) for item in inputs),
        "virtual_size": (record["weight"] + 3) // 4,
    }


def compare_providers(first, second):
    for field in ("txid", "version", "locktime", "weight"):
        if first[field] != second[field]:
            raise ValueError(f"Providers disagree on {field}")
    for field in ("block_hash", "block_height", "block_time"):
        if first["status"][field] != second["status"][field]:
            raise ValueError(f"Providers disagree on {field}")
    result = transaction_profile(first)
    if result != transaction_profile(second):
        raise ValueError("Providers disagree on transaction features")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mempool_record", type=Path)
    parser.add_argument("blockstream_record", type=Path)
    args = parser.parse_args()
    first = json.loads(args.mempool_record.read_text())
    second = json.loads(args.blockstream_record.read_text())
    print(json.dumps(compare_providers(first, second), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
