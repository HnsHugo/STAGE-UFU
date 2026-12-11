# Public Bitcoin wallet-fingerprinting benchmark

Ishaan A. describes creating test transactions with several wallets in July and August 2023. The article's appendix lists 17 distinct transactions across seven wallet labels. The article gives versions for the wallet software and acknowledges the use of borrowed hardware wallets. The appendix gives a wallet label for each transaction. Per-transaction physical device models and signing records remain unavailable. [Article and methodology](https://ishaana.com/blog/wallet_fingerprinting/#methodology) · [Transaction appendix](https://ishaana.com/blog/wallet_fingerprinting/#appendix-b)

| Wallet label in the appendix | Transactions confirmed by both explorers |
|---|---:|
| Ledger | 4 |
| Trezor | 3 |
| Blue Wallet | 3 |
| Coinbase Wallet | 4 |
| Electrum | 1 |
| Exodus | 1 |
| Trust | 1 |
| **Total** | **17** |

Mempool.space and Blockstream agreed on the block hash, height and timestamp, as well as the transaction variables computed by the pilot. The confirmations span 14 July to 17 August 2023 UTC. All 17 transaction identifiers are distinct and separate from the three examples checked in the initial pilot.

## Observed overlap

The 17 examples yielded 16 distinct profiles when block height was excluded. One Ledger example and one Trezor example had identical values for every remaining variable in the extractor, including transaction version, locktime type, opt-in replacement signal, input and output counts and script types, number of inputs with witness data, and virtual size. A classifier given only those variables must assign the same prediction to both examples. This is an observed limitation of this feature set on the author's labels. [Feature extractor](extract_features.py)

The benchmark provides a small source for feature development and sanity checks. Transactions were produced for one study, so evaluation on independent operators and wallet configurations remains necessary. The MIT Digital Currency Initiative's project is a separate reference for on-chain fingerprint extraction and aggregate frequency. Its documented pipeline does not supply per-transaction signing-device labels. [MIT DCI project and pipeline](https://github.com/mit-dci/IsMyWalletUnique/tree/406b2ecaddd80514b1dd92024021330c3d6e70d5)

## Coldcard evidence

The 2023 benchmark does not cover Coldcard. A separate public Coldcard–Sparrow tutorial documents one confirmed mainnet example. The Plan ₿ Network Coldcard Mk4 guide shows a hardware signing and broadcast workflow, but its screenshots did not yield an independently verifiable transaction identifier. Its Coldcard Q guide uses testnet. The research still needs a historical cohort whose Coldcard use is documented before the July 2026 incident and whose inclusion is independent of whether its members moved funds afterward. [Coldcard–Sparrow mainnet tutorial](https://github.com/lostinbitcoin/categories/blob/b395948adde77ed19b707068a55b8cfa3a8c027f/categories/how-to/wallet/ColdcardGuide03.md) · [Mk4 guide](https://github.com/PlanB-Network/bitcoin-educational-content/blob/462a66022147663dd0089eb07367802865318d17/tutorials/wallet/coldcard-mk4/en.md) · [Coldcard Q guide](https://github.com/PlanB-Network/bitcoin-educational-content/blob/462a66022147663dd0089eb07367802865318d17/tutorials/wallet/coldcard-q/en.md)
