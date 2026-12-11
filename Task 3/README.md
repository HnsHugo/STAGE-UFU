# Task 3 — Wallet signing and exchange flows around Coldcard

This task investigates two questions following the July 2026 Coldcard incident. Can transaction signatures identify the signing device? Did Bitcoin inflows to attributed exchanges change around the public advisory?

| Study | Result | Data and method |
|---|---|---|
| Wallet signing | Software reproduced all six official Ledger test signatures and all six signatures from a host replay of the Coldcard firmware routine. | [Signing pilot](signatures/README.md) |
| Wallet fingerprints | Two Trezor transactions from a July 2026 Bitkit test session were confirmed on mainnet. A review of public releases found changes in transaction construction that affect several proposed wallet fingerprints. | [Version audit and newer evidence](wallet-type-analysis/wallet-version-audit.md) · [2023 benchmark](wallet-type-analysis/public-benchmark.md) |
| Exchange activity | Mean inflows rose from 17,686 to 19,878 BTC per day across the two 30-day windows, a descriptive increase of 12.4%. | [Exchange flow analysis](exchange-flows/README.md) |
| Historical wallet cohort | The historical hardware-specific question remains open. The current evidence establishes one self-reported Coldcard association. | [Requirements and evidence](#historical-wallet-cohort) |

The [Task 2 register](../Task%202/research/external_cases/source-membership-experiments/README.md) tracks incident source-address classification. Its labels describe membership in a documented incident cohort. Task 3 treats signer identity as a separate question.

## Event date and window

We use **30 July 2026 UTC** as day zero. Coinkite's advisory displays 30 July as its publication date, and its publication metadata resolves to the same UTC date. The metadata does not establish the exact time of the original public release. The dated source register reports an update on 31 July, and an independently timestamped public discussion mentions the issue at 01:27 UTC on 31 July. [Coinkite advisory](https://blog.coinkite.com/coldcard-mk3-seed-generation-warning/) · [Archived source register](https://github.com/alva-p/coldcard-weak-rng-research/blob/f93cfed16302bb91c8409fdee9ce5576a34b7e52/references/sources.yml) · [Public discussion](https://github.com/satsigner/satsigner/issues/465)

- Before the advisory: 30 June through 29 July, inclusive.
- Event day: 30 July, shown separately.
- After the advisory: 31 July through 29 August, inclusive.

## Historical wallet cohort

The [Coldcard source study](../Task%202/source_address_study/README.md) identifies 500 source addresses in four incident blocks. The [owner-report review](../Task%202/research/coldcard/owner_report_adjudication_20261030/README.md) ties one self-reported Coldcard association to a payment. This establishes a reporting trail for one case. The signing device used for the observed spend remains unknown.

[Coldcard Watch](https://github.com/bnt21/coldcard-watch) and public incident reconstructions track transactions related to the reported theft. Their selection targets the incident itself. An event study of user behavior needs wallets observed before the window, including wallets that made no transfer. A [public Coldcard–Sparrow tutorial](https://github.com/lostinbitcoin/categories/blob/b395948adde77ed19b707068a55b8cfa3a8c027f/categories/how-to/wallet/ColdcardGuide03.md) documents one confirmed mainnet signing example from 2022. The [2023 benchmark](wallet-type-analysis/public-benchmark.md) and [2026 Bitkit examples](wallet-type-analysis/wallet-version-audit.md#two-recent-trezor-transactions) provide transaction examples for feature evaluation. The historical Coldcard user cohort remains open.

A historical comparison would require contemporaneous wallet evidence, a cohort defined before the first observation day, a control group such as other documented hardware-wallet users, and date-appropriate exchange labels. Voluntary activity can be reported as the daily proportion of observed wallets sending to a known exchange, with transfer volume shown separately. The theft transactions are excluded from that cohort outcome. Unknown destinations remain unknown. The market-wide flow series provides aggregate context while the cohort question is unresolved.
