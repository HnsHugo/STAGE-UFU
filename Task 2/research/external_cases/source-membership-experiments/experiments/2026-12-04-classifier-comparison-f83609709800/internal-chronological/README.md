# Internal chronological comparison

Each incident is trained and tested separately. The unit of evaluation is an observation with documented source-cohort membership or a witness label. Each test block uses strictly earlier rows for training. Earlier rows in a physical dependency group represented in the test block are removed. Bitfinex source–witness triplets stay together. All four replays use the same settings for the ten classifiers and the two baseline methods. The BTCPay aggregate reproduces the published [BTCPay → BTCPay replay](../btcpay-chronological/README.md) exactly.

## Default decision thresholds

The table gives the method finding the most sources at no more than 5% observed false alerts. Each incident uses all chronological test blocks with both classes available after training exclusions. Rankings based on these observed test counts are descriptive.

| Test | Blocks scored by design | Method | Sources found | False alerts |
| --- | ---: | --- | ---: | ---: |
| Coldcard | 3 / 4 | Gaussian process | 432 / 437 (98.86%) | 21 / 850 (2.47%) |
| CryptoBilis | 1 / 2 | Gaussian process | 10 / 11 (90.91%) | 1 / 21 (4.76%) |
| Bitfinex | 19 / 20 | MLP | 599 / 699 (85.69%) | 53 / 1,398 (3.79%) |
| BTCPay | 14 / 16 | kNN | 516 / 1,891 (27.29%) | 15 / 1,778 (0.84%) |

### Same classifier across the four incidents

kNN uses the same settings and default threshold in each incident. Its fitted model is updated using the earlier rows eligible for each test block.

| Test | Sources found | False alerts |
| --- | ---: | ---: |
| Coldcard | 425 / 437 (97.25%) | 17 / 850 (2.00%) |
| CryptoBilis | 9 / 11 (81.82%) | 0 / 21 (0.00%) |
| Bitfinex | 598 / 699 (85.55%) | 66 / 1,398 (4.72%) |
| BTCPay | 516 / 1,891 (27.29%) | 15 / 1,778 (0.84%) |

## Threshold calibrated on training groups

This table only uses blocks whose earlier training rows support grouped calibration with a 5% witness cap. Coldcard and CryptoBilis have too little independent group support within their eligible earlier training observations for this step.

| Test | Blocks scored by design | Method | Sources found | False alerts |
| --- | ---: | --- | ---: | ---: |
| Coldcard | 0 / 4 | Unavailable | — | — |
| CryptoBilis | 0 / 2 | Unavailable | — | — |
| Bitfinex | 18 / 20 | MLP | 573 / 673 (85.14%) | 53 / 1,346 (3.94%) |
| BTCPay | 13 / 16 | RBF SVM | 582 / 1,884 (30.89%) | 25 / 1,764 (1.42%) |

The incidents retain different test populations and numbers of blocks. Pooled rates weight observations equally, so larger blocks contribute more. These are retrospective tests using documented labels and pre-reference features. Each incident's test blocks may share dependencies with one another. Missing method results and block-level coverage are recorded in the CSVs.

[Default-threshold chart](internal-comparison.png) · [Pooled results](results.csv) · [Per-block results](results-by-block.csv) · [Block coverage](fold-coverage.csv)
