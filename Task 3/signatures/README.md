# Bitcoin signing pilot

## Results

| Provenance | Test cases | Input signatures |
|---|---:|---:|
| Ledger's published Speculos test vectors | 5 | 6 |
| Trezor's published integration-test assertions | 2 | 2 |
| Offline software controls generated with OpenSSL | 16 | 24 |
| Coldcard firmware ECDSA routine replayed locally with its pinned secp256k1 library | 5 | 6 |

The first three groups are in the [initial inventory](results/exemples-signature.csv), with [verification metadata](results/verification.json). The [Coldcard examples](results/exemples-coldcard.csv) reuse the same six Ledger input cases for the paired analysis. These rows describe test cases and the sources of their signatures. The cases were never broadcast.

| Paired comparison | Identical signature bytes |
|---|---:|
| Ledger fixtures and software RFC6979 without low-R grinding | 6 / 6 |
| Coldcard routine and software RFC6979 with low-R grinding | 6 / 6 |
| Ledger fixtures and Coldcard routine | 3 / 6 |

[Paired comparisons](results/comparaison-signatures-appariees.csv) · [Verification receipt and source revisions](results/verification-signatures-appariees.json)

## Method

The paired replay holds the test key, unsigned transaction, spent-output data and sighash type fixed for each case. Key derivation is checked against the public test fixture. The host runs the pinned Coldcard firmware's ECDSA and DER serialization routines against the secp256k1 revision specified by its libngu submodule. The host adapter implements the library call used by the routine. Ledger outputs come from the vendor's expected Speculos results. embit generates software signatures with its low-R option enabled and disabled. OpenSSL independently verifies all four signatures per case. A second replay produced byte-identical tables and receipts.

The Trezor examples verify the expected ECDSA signatures against the legacy P2PKH script derived from the public key in each serialized test input. They do not independently verify the historical funding outputs. The 24 OpenSSL controls use generated keys and artificial outpoints, and use fresh randomness on each run. The paired experiment instead uses pinned test vectors and is deterministic.

## Interpretation

A software signer and a wallet firmware routine can emit identical signature bytes for the same key and message. The observed matches rule out uniquely identifying the signer from the signature alone in those cases. The pilot covers five paired test transactions, including two native SegWit templates. It provides no population-level estimate for a Random Forest, hardware-in-the-loop validation, or July–August user labels. The full Coldcard simulator build was blocked by dependency access. A new device study would use matched transaction templates and reserve whole wallets and software versions for evaluation.

## Reproduction

Use the revisions in the verification receipts. The programs expect sibling checkouts named `ledger`, `trezor`, `coldcard`, `embit`, and `hwi` under `--upstream`. Python 3.11 or later and `cryptography` are required. For the Coldcard replay, initialize its libngu submodule and the pinned secp256k1 submodule within libngu. From that secp256k1 checkout, compile the host library with the parameters in the pinned [libngu build file](https://github.com/switck/libngu/blob/4d9af8424ac9183cb3cbb546978c4d05190231e9/ngu/lib_secp256k1.c).

```sh
gcc -O2 -shared -fPIC -DENABLE_MODULE_RECOVERY=1 \
  -DECMULT_WINDOW_SIZE=8 -DCOMB_BLOCKS=11 -DCOMB_TEETH=6 \
  -Iinclude -Isrc src/secp256k1.c src/precomputed_ecmult.c \
  src/precomputed_ecmult_gen.c -o /tmp/libcoldcard-secp256k1.so
```

Run from this directory with paths to the pinned checkouts and a fresh results directory.

```sh
python prepare_examples.py --upstream /path/to/checkouts --output /path/to/output
python compare_matched_signatures.py --upstream /path/to/checkouts \
  --library /tmp/libcoldcard-secp256k1.so --output /path/to/output
```

The CSVs include measurements derived from public test fixtures and synthetic controls. They omit signing keys, addresses, raw transactions and raw signatures. Consult the [Ledger source and license](https://github.com/LedgerHQ/app-bitcoin/tree/25f1282beb63e862e6e3783f6f7a74ec22744602), the [Trezor test source with its license header](https://github.com/trezor/trezor-firmware/blob/a78232d711b16bae090315bd722284b4cb5fbdf7/tests/device_tests/bitcoin/test_signtx.py), and the [Coldcard source and license](https://github.com/Coldcard/firmware/tree/182bcbcf5425afc5b2a2e4ca2af40fa75e0b2573).
