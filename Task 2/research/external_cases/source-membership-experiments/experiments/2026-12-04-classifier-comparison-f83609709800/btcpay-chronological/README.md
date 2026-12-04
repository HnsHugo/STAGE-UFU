# Chronological BTCPay → BTCPay evaluation

The audited cohort contains 3,028 sources and 2,237 witnesses. For each block in chronological order, fitted models use earlier BTCPay observations only. Every earlier observation in a physical component represented in the test block is removed from that fit. Model preprocessing and threshold calibration use the retained training rows. Calibration uses predictions on held-out training groups and a 5% witness false-alert cap. The label is documented source-cohort membership.

The first block has no earlier training data. After exclusions, the second block has no earlier sources. The third block supports a default-threshold fit, but no grouped calibration. Default thresholds therefore cover **14 of 16 blocks** with **1,891 sources and 1,778 witnesses**. The comparison below uses the **same 13 test blocks** at both operating points with **1,884 sources and 1,764 witnesses**.

| Method | Default sources found | Default false alerts | Calibrated sources found | Calibrated false alerts |
| --- | ---: | ---: | ---: | ---: |
| Gaussian NB | 1,863 (98.89%) | 941 (53.34%) | 0 (0.00%) | 0 (0.00%) |
| Inactivity + balance | 1,537 (81.58%) | 296 (16.78%) | 493 (26.17%) | 119 (6.75%) |
| kNN | 516 (27.39%) | 15 (0.85%) | 513 (27.23%) | 15 (0.85%) |
| Decision tree | 409 (21.71%) | 21 (1.19%) | 407 (21.60%) | 13 (0.74%) |
| Gaussian process | 7 (0.37%) | 14 (0.79%) | 7 (0.37%) | 25 (1.42%) |
| RBF SVM | 6 (0.32%) | 9 (0.51%) | 582 (30.89%) | 25 (1.42%) |
| MLP | 2 (0.11%) | 4 (0.23%) | 8 (0.42%) | 16 (0.91%) |
| Random forest | 1 (0.05%) | 1 (0.06%) | 2 (0.11%) | 4 (0.23%) |
| AdaBoost | 0 (0.00%) | 0 (0.00%) | 5 (0.27%) | 6 (0.34%) |
| Linear SVM | 0 (0.00%) | 0 (0.00%) | 0 (0.00%) | 0 (0.00%) |
| Inactivity | — | — | 10 (0.53%) | 91 (5.16%) |
| QDA | — | — | — | — |

A dash indicates a missing pooled result for the complete comparison window. The inactivity rule has no default decision threshold. The per-block CSV records numerical failures and calibration availability.

Among methods with a training-calibrated threshold and at most 5% observed false alerts, RBF SVM finds the most sources (582). Block 12 accounts for 559 of those detections.

[Classifier chart](btcpay-to-btcpay.png) · [Pooled results](results.csv) · [Per-block results](results-by-block.csv) · [Block coverage](fold-coverage.csv)

The experiment is a retrospective replay inside one incident. Test blocks may be connected to each other and the pooled figures weight blocks with more observations more heavily. The model settings are fixed to those of the parent comparison. A test false-alert rate below 5% is descriptive. The calculation uses existing audited features computed before each reference block and the documented labels assembled for the study.
