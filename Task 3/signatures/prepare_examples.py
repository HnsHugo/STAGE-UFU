"""Build a local inventory of public wallet test cases and software controls."""

import argparse
import ast
from collections import Counter
import csv
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
import tomllib

from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec, utils


def checked_signature(public_key, signature, digest):
    key = ec.EllipticCurvePublicKey.from_encoded_point(ec.SECP256K1(), public_key)
    key.verify(signature, digest, ec.ECDSA(utils.Prehashed(hashes.SHA256())))
    return utils.decode_dss_signature(signature)


def row(case, family, evidence, matched_shape, tx, input_index, script_type, signature, check):
    r, s = utils.decode_dss_signature(signature[:-1])
    return {
        "case": case,
        "family": family,
        "provenance": evidence,
        "template": matched_shape,
        "input_index": input_index,
        "input_count": len(tx.vin),
        "output_count": len(tx.vout),
        "input_script_type": script_type,
        "tx_version": tx.version,
        "locktime": tx.locktime,
        "sequence": tx.vin[input_index].sequence,
        "signature_der_bytes": len(signature) - 1,
        "r_bits": r.bit_length(),
        "s_bits": s.bit_length(),
        "sighash_type": signature[-1],
        "verification": check,
    }


def ledger_examples(root, psbt):
    definition = root / "test_vectors/sign_psbt.toml"
    data = tomllib.loads(definition.read_text())
    for case in data["case"]:
        if not any(item.get("signature") for item in case.get("expected_signatures", [])):
            continue
        encoded = (root / "tests" / case["psbt_file"]).read_bytes()
        packet = psbt.PSBT.parse(encoded) if encoded.startswith(b"psbt\xff") else psbt.PSBT.from_string(encoded.decode().strip())
        for item in case["expected_signatures"]:
            i, sighash = item["input_index"], item["sighash_type"]
            raw = bytes.fromhex(item["signature"])
            if raw[-1] != sighash:
                raise ValueError("Ledger fixture sighash byte disagrees with manifest")
            checked_signature(bytes.fromhex(item["pubkey"]), raw[:-1], packet.sighash(i, sighash=sighash))
            yield row(case["name"], "Ledger", "official_speculos_expected", case["descriptor_template"],
                      packet.tx, i, packet.utxo(i).script_pubkey.script_type(), raw, "ecdsa_verified")


def trezor_examples(root, script, transaction):
    definition = root / "tests/device_tests/bitcoin/test_signtx.py"
    module = ast.parse(definition.read_text())
    for function in module.body:
        if not isinstance(function, ast.FunctionDef) or not function.name.startswith("test_"):
            continue
        network_calls = [
            n.args[1].value for n in ast.walk(function)
            if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
            and n.func.attr == "sign_tx" and len(n.args) >= 2
            and isinstance(n.args[1], ast.Constant) and isinstance(n.args[1].value, str)
        ]
        if network_calls != ["Testnet"]:
            continue
        expected = []
        for n in ast.walk(function):
            if not isinstance(n, ast.Assert) or not isinstance(n.test, ast.Compare):
                continue
            if ast.unparse(n.test.left) != "serialized_tx.hex()" or len(n.test.comparators) != 1:
                continue
            literal = n.test.comparators[0]
            if isinstance(literal, ast.Constant) and isinstance(literal.value, str):
                expected.append(literal.value)
        for raw in expected:
            tx = transaction.Transaction.parse(bytes.fromhex(raw))
            for i, inp in enumerate(tx.vin):
                encoded = inp.script_sig.data
                if not encoded or len(inp.witness.items) != 0:
                    continue
                signature = encoded[1:1 + encoded[0]]
                pubkey_push = encoded[1 + encoded[0]:]
                if signature[-1] != 1 or len(pubkey_push) not in (34, 66):
                    continue
                if pubkey_push[0] != len(pubkey_push) - 1:
                    continue
                from embit.ec import PublicKey
                public = PublicKey.parse(pubkey_push[1:])
                spent_script = script.p2pkh(public)
                checked_signature(pubkey_push[1:], signature[:-1], tx.sighash_legacy(i, spent_script))
                yield row(function.name, "Trezor", "official_integration_expected", "p2pkh",
                          tx, i, "p2pkh", signature, "ecdsa_verified_with_derived_p2pkh")


def software_examples(script, transaction):
    from embit.ec import PublicKey
    for n_inputs in (1, 2):
        for case in range(8):
            identifier = f"software-wpkh-{n_inputs}in-{case:02}"
            inputs = [
                transaction.TransactionInput(sha256(f"{identifier}-prevout-{i}".encode()).digest(), 0)
                for i in range(n_inputs)
            ]
            # Generated keys and artificial outpoints exist only for this offline experiment.
            recipient = ec.generate_private_key(ec.SECP256K1()).public_key()
            pub = recipient.public_bytes(serialization.Encoding.X962, serialization.PublicFormat.CompressedPoint)
            destination = script.p2wpkh(PublicKey.parse(pub))
            outputs = [transaction.TransactionOutput(50_000, destination),
                       transaction.TransactionOutput(49_000 * n_inputs, destination)]
            tx = transaction.Transaction(version=2, vin=inputs, vout=outputs)
            for i in range(n_inputs):
                key = ec.generate_private_key(ec.SECP256K1())
                public = key.public_key().public_bytes(
                    serialization.Encoding.X962, serialization.PublicFormat.CompressedPoint
                )
                digest = tx.sighash_segwit(i, script.p2pkh(PublicKey.parse(public)), 100_000)
                der = key.sign(digest, ec.ECDSA(utils.Prehashed(hashes.SHA256())))
                checked_signature(public, der, digest)
                yield row(identifier, "OpenSSL", "software_generated_offline", "wpkh(@0/**)",
                          tx, i, "p2wpkh", der + b"\x01", "ecdsa_verified")


def commit(root):
    return subprocess.check_output(["git", "-C", str(root), "rev-parse", "HEAD"], text=True).strip()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--upstream", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    root = args.upstream
    sys.path.insert(0, str(root / "embit/src"))
    from embit import psbt, script, transaction

    records = [*ledger_examples(root / "ledger", psbt),
               *trezor_examples(root / "trezor", script, transaction),
               *software_examples(script, transaction)]
    signatures = Counter(r["family"] for r in records)
    if not all(signatures[family] for family in ("Ledger", "Trezor", "OpenSSL")):
        raise RuntimeError("One of the expected evidence groups is empty")
    args.output.mkdir(parents=True, exist_ok=True)
    destination = args.output / "exemples-signature.csv"
    with destination.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(records[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(records)
    summary = {
        "input_signatures": dict(signatures),
        "test_cases": dict(Counter(family for family, _ in {(r["family"], r["case"]) for r in records})),
        "coldcard_status": "no_signer_output_verified",
        "broadcast": False,
        "raw_signatures_exported": False,
        "commits": {repo: commit(root / repo) for repo in ("ledger", "trezor", "embit", "hwi", "coldcard")},
        "csv_sha256": sha256(destination.read_bytes()).hexdigest(),
    }
    (args.output / "verification.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary))


if __name__ == "__main__":
    main()
