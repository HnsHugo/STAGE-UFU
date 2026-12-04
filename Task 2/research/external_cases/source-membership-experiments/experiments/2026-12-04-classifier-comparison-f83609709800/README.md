# Scikit-learn classifiers across four Bitcoin incidents

The ten gallery classifiers and two established references were evaluated across 225 ordered training–test pairs. The outcome is membership in the documented source cohort. The reference event for each observation is its confirmed Bitcoin payment.

| Cohort | Sources | Witnesses | Total |
| --- | ---: | ---: | ---: |
| Bitfinex | 706 | 1,412 | 2,118 |
| BTCPay | 3,028 | 2,237 | 5,265 |
| Coldcard | 500 | 963 | 1,463 |
| CryptoBilis | 122 | 207 | 329 |

## Matrix coverage

- **151 of 225** pairs yield complete pooled scores at one or more operating points.
- **57 of 225** pairs yield complete pooled scores at the operating point calibrated with a 5% witness false-alert cap on training folds.
- **55 of 225** pairs contain a method that finds at least one source and stays at or below 5% observed false alerts.

The matrix retains unavailable outcomes, including insufficient group support and numerical failures. Ranking methods using each test population is descriptive. The calibrated thresholds and method settings were set from the training data and the documented gallery example.

[Full aggregate matrix](matrix.csv) · [Matrix overview](matrix-overview.png) · [Twelve direct-transfer charts](external-transfers.pdf)

[Internal chronological comparison](internal-chronological/README.md) covers the four incidents with the same forward-testing protocol.

## Direct-transfer charts

Each chart shows recall and observed false alerts at the model's default decision threshold. Bitfinex-trained comparisons also show the threshold calibrated on held-out training groups. The dashed line marks 5% false alerts on the test population. A dash marks an unavailable score. The observed test rate at the default threshold is descriptive.

| Training → test | Figure | Grouped 5% calibration |
| --- | --- | --- |
| Coldcard → CryptoBilis | [PNG](transfer-charts/coldcard-to-cryptobilis.png) | Unavailable |
| Coldcard → BTCPay | [PNG](transfer-charts/coldcard-to-btcpay.png) | Unavailable |
| Coldcard → Bitfinex | [PNG](transfer-charts/coldcard-to-bitfinex.png) | Unavailable |
| CryptoBilis → Coldcard | [PNG](transfer-charts/cryptobilis-to-coldcard.png) | Unavailable |
| CryptoBilis → BTCPay | [PNG](transfer-charts/cryptobilis-to-btcpay.png) | Unavailable |
| CryptoBilis → Bitfinex | [PNG](transfer-charts/cryptobilis-to-bitfinex.png) | Unavailable |
| BTCPay → Coldcard | [PNG](transfer-charts/btcpay-to-coldcard.png) | Unavailable |
| BTCPay → CryptoBilis | [PNG](transfer-charts/btcpay-to-cryptobilis.png) | Unavailable |
| BTCPay → Bitfinex | [PNG](transfer-charts/btcpay-to-bitfinex.png) | Unavailable |
| Bitfinex → Coldcard | [PNG](transfer-charts/bitfinex-to-coldcard.png) | Available |
| Bitfinex → CryptoBilis | [PNG](transfer-charts/bitfinex-to-cryptobilis.png) | Available |
| Bitfinex → BTCPay | [PNG](transfer-charts/bitfinex-to-btcpay.png) | Available |

In the matrix overview, a gray cell on the right indicates that a pooled score at the grouped calibration threshold is unavailable. A colored cell at 0% means a pooled score exists, but no method found a source while meeting the observed 5% cap. The left panel reports average precision over the available rankings. Average precision depends in part on the fraction of sources in the evaluation population.

## How to read BTCPay

The [chronological BTCPay → BTCPay supplement](btcpay-chronological/README.md) uses a forward split with per-test-block exclusion of linked training observations.


The 5,265 audited histories represent one evaluation group when observations linked by physical dependencies or a reference block are kept together. The 16 distinct reference blocks are connected through those links. Training on BTCPay alone therefore supports external scoring at default thresholds, while group-held-out calibration and an internal BTCPay split are unavailable.

When Coldcard is the training cohort, the cross-incident physical-overlap rule excludes 2,989 of BTCPay's 3,028 sources and 398 of its 2,237 witnesses. With CryptoBilis as training cohort, the same number of sources and 376 witnesses are excluded. Those two evaluations cover 39 BTCPay sources each. Bitfinex training retains all 5,265 BTCPay histories in one test group.

On the full Bitfinex → BTCPay test population, the SVM RBF at its default threshold finds 1,073 of 3,028 sources with 98 of 2,237 false alerts (4.38%). At its individually calibrated threshold, the SVM RBF finds 1,482 sources with 118 false alerts (5.27%), while kNN finds 447 sources with 62 false alerts (2.77%). Both thresholds and the single-group evaluation should be considered when comparing these figures.

## Direct Bitfinex to BTCPay transfer

All methods use the same 5,265 BTCPay observations in one test group. This is a chronological comparison by reference block. The evaluation remains exploratory.

| Method | Sources found / 3,028 | False alerts / 2,237 | Observed false-alert rate |
| --- | ---: | ---: | ---: |
| AdaBoost | 2004 | 237 | 10.59% |
| Inactivity | 1853 | 221 | 9.88% |
| Random forest | 1729 | 174 | 7.78% |
| Gaussian process | 1598 | 159 | 7.11% |
| RBF SVM | 1482 | 118 | 5.27% |
| Linear SVM | 857 | 189 | 8.45% |
| Inactivity + balance | 798 | 179 | 8.00% |
| MLP | 645 | 133 | 5.95% |
| kNN | 447 | 62 | 2.77% |
| Decision tree | 0 | 0 | 0.00% |
| Gaussian NB | 0 | 0 | 0.00% |
| QDA | — | — | Unavailable (calibration LinAlgError) |

[Classifier chart](bitfinex-to-btcpay.png)

## Other direct transfers under 5% observed false alerts

The following table gives the method with the most sources found among the methods meeting the observed cap in each evaluable direct transfer. Candidates that found zero sources and comparisons without an eligible method are available in the full matrix.

| Training → test | Method | Sources found | False alerts |
| --- | --- | ---: | ---: |
| Bitfinex → Coldcard | RBF SVM | 222 / 500 | 44 / 963 (4.57%) |
| Bitfinex → CryptoBilis | Gaussian process | 114 / 122 | 10 / 206 (4.85%) |
| Bitfinex → BTCPay | kNN | 447 / 3,028 | 62 / 2,237 (2.77%) |

## Protocol

The study retains transaction-level and inherited physical dependencies. External observations sharing a physical component or reference block with a training identity are excluded. Physical links and reference blocks define groups within training and test populations. Bitfinex comparison triplets remain intact. Cross-validation and cutoff calibration hold out whole groups. Nested calibration uses the training partition of each outer fold. The published strict four-incident evaluation remains the primary result and this analysis is a sensitivity comparison.

The classifiers use the [scikit-learn gallery example](https://scikit-learn.org/stable/auto_examples/classification/plot_classifier_comparison.html), with signed-log predictors, training-only median imputation, removal of training-constant columns, missingness indicators and standardization. The Gaussian process uses a fixed RBF kernel and at most 1,200 stratified training rows per fit to bound computation. All test rows remain eligible under the same rules as for the other classifiers.

[Prior four-incident evaluation](../2026-12-04-four-incident-expanded-matrix-dbdd930ede74/README.md)
