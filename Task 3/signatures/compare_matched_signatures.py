"""Replay paired public testnet signatures on a host, with pinned vendor sources."""

import argparse
import ast
import csv
import ctypes
from hashlib import sha256
import json
from pathlib import Path
import struct
from subprocess import check_output
import sys
import tomllib
from types import SimpleNamespace

from prepare_examples import checked_signature, commit, row


class RecoverableSignature(ctypes.Structure):
    _fields_ = [("data", ctypes.c_ubyte * 65)]


class ColdcardBackend:
    """Host equivalent of the MicroPython binding in libngu's ngu/k1.c."""

    def __init__(self, path):
        library = ctypes.CDLL(str(path.resolve()))
        pointer = ctypes.c_void_p
        sig_pointer = ctypes.POINTER(RecoverableSignature)
        self.create = library.secp256k1_context_create
        self.create.argtypes = [ctypes.c_uint]
        self.create.restype = pointer
        self.destroy = library.secp256k1_context_destroy
        self.destroy.argtypes = [pointer]
        self.destroy.restype = None
        self.sign_recoverable = library.secp256k1_ecdsa_sign_recoverable
        self.sign_recoverable.argtypes = [pointer, sig_pointer, ctypes.c_char_p,
                                          ctypes.c_char_p, pointer, ctypes.c_char_p]
        self.sign_recoverable.restype = ctypes.c_int
        self.serialize = library.secp256k1_ecdsa_recoverable_signature_serialize_compact
        self.serialize.argtypes = [pointer, pointer, ctypes.POINTER(ctypes.c_int), sig_pointer]
        self.serialize.restype = ctypes.c_int
        self.nonce_function = pointer.in_dll(library, "secp256k1_nonce_function_default")
        self.ctx = self.create(1)  # SECP256K1_CONTEXT_NONE
        if not self.ctx:
            raise RuntimeError("Cannot create secp256k1 context")

    def sign(self, key, digest, counter):
        signature = RecoverableSignature()
        nonce_data = counter.to_bytes(32, "little") if counter else None
        if self.sign_recoverable(self.ctx, ctypes.byref(signature), digest, key,
                                 self.nonce_function, nonce_data) != 1:
            raise RuntimeError("secp256k1 rejected fixture input")
        compact = ctypes.create_string_buffer(64)
        recid = ctypes.c_int()
        if self.serialize(self.ctx, compact, ctypes.byref(recid), ctypes.byref(signature)) != 1:
            raise RuntimeError("Cannot serialize fixture signature")
        payload = bytes([31 + recid.value]) + compact.raw
        return SimpleNamespace(to_bytes=lambda: payload)


def compile_firmware_signer(root, backend):
    signs = ast.parse((root / "shared/psbt.py").read_text())
    der = ast.parse((root / "shared/serializations.py").read_text())
    sign_function, = [
        f for f in ast.walk(signs) if isinstance(f, ast.FunctionDef) and f.name == "ecdsa_grind_sign"
    ]
    der_function, = [
        f for f in der.body if isinstance(f, ast.FunctionDef) and f.name == "ser_sig_der"
    ]
    namespace = {"ngu": SimpleNamespace(secp256k1=backend), "struct": struct}
    tree = ast.Module(body=[der_function, sign_function], type_ignores=[])
    exec(compile(tree, "Coldcard pinned ECDSA functions", "exec"), namespace)
    return namespace["ecdsa_grind_sign"]


def compare(upstream, backend):
    sys.path.insert(0, str(upstream / "embit/src"))
    from embit import bip32, bip39, ec, psbt

    root = upstream / "ledger"
    fixture = tomllib.loads((root / "test_vectors/fixtures.toml").read_text())
    if fixture["network"] != "test":
        raise RuntimeError("Only official testnet fixtures can enter the replay")
    master = bip32.HDKey.from_seed(bip39.mnemonic_to_seed(fixture["mnemonic"]))
    cases = tomllib.loads((root / "test_vectors/sign_psbt.toml").read_text())["case"]
    sign_coldcard = compile_firmware_signer(upstream / "coldcard", backend)
    results, examples = [], []
    for case in cases:
        ecdsa = [sig for sig in case.get("expected_signatures", []) if "signature" in sig]
        if not ecdsa:
            continue
        encoded = (root / "tests" / case["psbt_file"]).read_bytes()
        packet = psbt.PSBT.parse(encoded) if encoded.startswith(b"psbt\xff") else psbt.PSBT.from_string(encoded.decode().strip())
        for sig in ecdsa:
            index, sighash = sig["input_index"], sig["sighash_type"]
            public = ec.PublicKey.parse(bytes.fromhex(sig["pubkey"]))
            derivation = packet.inputs[index].bip32_derivations[public]
            if derivation.fingerprint != master.my_fingerprint:
                raise RuntimeError("Fixture key fingerprint differs")
            child = master.derive(derivation.derivation)
            if child.get_public_key() != public:
                raise RuntimeError("Derived fixture public key differs")
            digest = packet.sighash(index, sighash=sighash)
            ledger = bytes.fromhex(sig["signature"])
            coldcard = sign_coldcard(child.key.secret, digest, sighash)
            software_rfc6979 = child.key.sign(digest, grind=False).serialize() + bytes([sighash])
            software_low_r = child.key.sign(digest, grind=True).serialize() + bytes([sighash])
            for signature in (ledger, coldcard, software_rfc6979, software_low_r):
                if signature[-1] != sighash:
                    raise RuntimeError("Unexpected sighash byte")
                checked_signature(public.sec(), signature[:-1], digest)
            results.append({
                "case": case["name"], "input_index": index,
                "same_ledger_software_rfc6979": ledger == software_rfc6979,
                "same_coldcard_software_low_r": coldcard == software_low_r,
                "same_coldcard_ledger": coldcard == ledger,
                "ledger_der_bytes": len(ledger) - 1,
                "coldcard_der_bytes": len(coldcard) - 1,
                "cryptographic_checks_passed": 4,
            })
            examples.append(row(case["name"], "Coldcard", "host_replay_of_firmware_routine",
                                case["descriptor_template"], packet.tx, index,
                                packet.utxo(index).script_pubkey.script_type(), coldcard,
                                "ecdsa_verified"))
    if len(results) != 6:
        raise RuntimeError(f"Expected 6 matched ECDSA inputs, got {len(results)}")
    return results, examples


def write_csv(path, records):
    with path.open("w", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=list(records[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(records)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--upstream", type=Path, required=True)
    parser.add_argument("--library", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    roots = {
        "ledger": args.upstream / "ledger",
        "coldcard": args.upstream / "coldcard",
        "embit": args.upstream / "embit",
        "libngu": args.upstream / "coldcard/external/libngu",
        "secp256k1": args.upstream / "coldcard/external/libngu/libs/secp256k1",
    }
    commits = {name: commit(path) for name, path in roots.items()}
    for path in roots.values():
        if check_output(["git", "-C", str(path), "status", "--porcelain",
                         "--untracked-files=no", "--ignore-submodules=all"], text=True).strip():
            raise RuntimeError(f"Locally modified source: {path.name}")
    args.output.mkdir(parents=True, exist_ok=True)
    backend = ColdcardBackend(args.library)
    try:
        results, examples = compare(args.upstream, backend)
    finally:
        backend.destroy(backend.ctx)
    tables = {"comparaison-signatures-appariees.csv": results, "exemples-coldcard.csv": examples}
    for name, records in tables.items():
        write_csv(args.output / name, records)
    manifest = {
        "matched_inputs": len(results),
        "test_cases": len({record["case"] for record in results}),
        "ecdsa_checks_passed": sum(record["cryptographic_checks_passed"] for record in results),
        "equality_counts": {key: sum(record[key] for record in results)
                            for key in results[0] if key.startswith("same_")},
        "coldcard": "pinned firmware ECDSA routine replayed on host with pinned libsecp256k1",
        "ledger": "expected public Speculos fixtures",
        "software": "embit RFC6979 with low-R grinding disabled or enabled",
        "broadcast": False,
        "commits": commits,
        "files_sha256": {name: sha256((args.output / name).read_bytes()).hexdigest() for name in tables},
    }
    (args.output / "verification-signatures-appariees.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(json.dumps(manifest))


if __name__ == "__main__":
    main()
