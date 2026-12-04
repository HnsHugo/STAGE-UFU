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
