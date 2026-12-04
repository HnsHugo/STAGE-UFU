# Four-incident model evaluation with expanded BTCPay and Bitfinex

The outcome is documented source-cohort membership at the address's reference payment. Witnesses are comparison observations from the same incident. Features use confirmed transactions strictly before the reference block. See the [frozen evaluation protocol](PROTOCOL.md) and [method inventory](methods.csv).

| Incident | Sources | Witnesses | Linked groups |
| --- | ---: | ---: | ---: |
| Coldcard | 500 | 963 | 1 |
| CryptoBilis | 122 | 207 | 1 |
| BTCPay | 3028 | 2237 | 1 |
| Bitfinex | 706 | 1412 | 2 |

These are the eligible populations before excluding links to the specific training set. The overlap audit retained eight historical addresses with an unavailable replay as identity records outside model fitting and scoring.

## Expanded cohorts and direct transfers

The input contains the 5,265 audited BTCPay histories from the partial expansion. The 147 incomplete BTCPay witnesses are outside the evaluation. The Bitfinex input contains 2,118 complete histories before model eligibility and overlap restrictions. Eight Coldcard histories with unavailable detailed evidence still contribute known identities. The methods and thresholds follow the established four-incident protocol. The two direct transfers below reuse the same test observations across methods within each direction.

53 of 225 pairs have complete pooled metrics at an alternative operating point. No pair supports the prespecified 5% calibration with suitable independent training groups. The main cross-incident dependency component leaves no external BTCPay test population when Bitfinex alone is used for training.

| Training → test | Sources / witnesses after quarantine | Groups | Inactivity + balance logistic, TP / FP | Best under 5% realized, TP / FP | Tree at 0.50, TP / FP |
| --- | ---: | ---: | --- | --- | --- |
| btcpay → bitfinex | 7 / 14 | 1 | no valid grouped calibration | — | 0 / 1 (7.1%) |
| bitfinex → btcpay | 0 / 0 | 0 | empty after eligibility or quarantine | — | — |

Observed percentages are computed over the eligible witnesses in each test. A dash indicates that no method had a scorable result within the realized budget. All method rows and unavailable results appear in the CSV files.

## Phase 1 · External Bitfinex evaluation

All seven transfers use training references after Bitfinex and are retrospective. The table gives the most sources retrieved among configurations within the realized false-alert budget, using fewer false alerts and then AP to break ties. These summaries describe the results. They did not drive model or threshold selection.

The pilot-unseen and all-eligible tests each retain seven sources and fourteen witnesses in one group. Fixed-threshold results can be calculated on those observations. Grouped calibration for the five-percent operating point is unavailable.

| Training | Test population | Sources / witnesses | Groups | Most sources retrieved within 5% realized | Inactivity TP / FP |
| --- | --- | ---: | ---: | --- | ---: |
| Coldcard | Pilot-unseen | 7 / 14 | 1 | Unavailable | — |
| Coldcard | All eligible | 7 / 14 | 1 | Unavailable | — |
| CryptoBilis | Pilot-unseen | 7 / 14 | 1 | Unavailable | — |
| CryptoBilis | All eligible | 7 / 14 | 1 | Unavailable | — |
| BTCPay | Pilot-unseen | 7 / 14 | 1 | Unavailable | — |
| BTCPay | All eligible | 7 / 14 | 1 | Unavailable | — |
| Coldcard + CryptoBilis | Pilot-unseen | 7 / 14 | 1 | Unavailable | — |
| Coldcard + CryptoBilis | All eligible | 7 / 14 | 1 | Unavailable | — |
| Coldcard + BTCPay | Pilot-unseen | 7 / 14 | 1 | Unavailable | — |
| Coldcard + BTCPay | All eligible | 7 / 14 | 1 | Unavailable | — |
| CryptoBilis + BTCPay | Pilot-unseen | 7 / 14 | 1 | Unavailable | — |
| CryptoBilis + BTCPay | All eligible | 7 / 14 | 1 | Unavailable | — |
| Coldcard + CryptoBilis + BTCPay | Pilot-unseen | 7 / 14 | 1 | Unavailable | — |
| Coldcard + CryptoBilis + BTCPay | All eligible | 7 / 14 | 1 | Unavailable | — |

Among 0 scorable budget-calibrated method and training-set results on the all-eligible test, 0 exceeded 5% realized false alerts. The full table includes weak and unavailable results, the two test populations, and applicable historical operating points. [Phase 1 results](phase1.csv)

The two Bitfinex populations coincide after the external overlap quarantine across all seven training sets. They contain seven sources and fourteen witnesses in one connected group. A single false alert would represent 7.1% of witnesses. The results give one group-level observation of transfer.

## Phase 2 · Exploratory four-incident benchmark

The matrix covers all 225 ordered train and test pairs. Its seven legacy-to-Bitfinex pairs overlap Phase 1. The reuse flag identifies predictions reused with identical training observations, grouping and test population. The all-eligible sensitivity defines the matching Phase 1 population.

| Pair type | Cells accounted for | Cells with a scorable budget result | Scorable budget method rows / total |
| --- | ---: | ---: | ---: |
| Disjoint | 50 | 0 | 0 / 1600 |
| Diagonal | 15 | 0 | 0 / 480 |
| Overlap | 160 | 0 | 0 / 5120 |

Classification counts, recall, precision, AP, realized false-alert rate and group counts are reported per test incident and in a pooled view. Of the 0 complete pooled budget results, 0 use training references after a tested reference. AP for pooled mixed fits describes a pooled ranking across fold-specific and external scores, whose scales can differ. The repeated populations and nested cross-validation make this an exploratory benchmark.

[Disjoint pairs](matrix-disjoint.csv) · [Diagonals](matrix-diagonal.csv) · [Other overlaps](matrix-overlap.csv)

| Reason a pooled budget result is unavailable | Method rows |
| --- | ---: |
| `no_valid_grouped_calibration` | 864 |
| `empty_after_eligibility_or_quarantine` | 672 |
| `partial_incident_coverage:coldcard\|cryptobilis` | 480 |
| `partial_incident_coverage:coldcard\|btcpay` | 480 |
| `partial_incident_coverage:coldcard\|bitfinex` | 480 |
| `partial_incident_coverage:cryptobilis\|btcpay` | 480 |
| `partial_incident_coverage:cryptobilis\|bitfinex` | 480 |
| `partial_incident_coverage:btcpay\|bitfinex` | 480 |
| `partial_incident_coverage:coldcard\|cryptobilis\|btcpay` | 480 |
| `partial_incident_coverage:coldcard\|cryptobilis\|bitfinex` | 480 |
| `partial_incident_coverage:coldcard\|btcpay\|bitfinex` | 480 |
| `partial_incident_coverage:cryptobilis\|btcpay\|bitfinex` | 480 |
| `partial_incident_coverage:coldcard\|cryptobilis\|btcpay\|bitfinex` | 480 |
| `no_valid_grouped_outer_split` | 384 |

A blank metric indicates that its denominator, two-class ranking, or full population coverage is unavailable. Incident-level predictions from evaluable portions of mixed tests retain their own aggregate results.

## Dependency audit

| Incident combination in cross-incident components | Components |
| --- | ---: |
| Bitfinex + BTCPay + Coldcard + CryptoBilis | 1 |

The identities of observations with incomplete histories still contributed known dependencies. The protocol audits exact feature matches separately because identical aggregates can arise from distinct histories. Physical dependencies control the splits. The two independent component calculations agreed, and confusion counts and AP were checked by independent calculations.

## Candidate decision

The candidate remains supported by the existing registry comparison. Phase 1 is retrospective, and Phase 2 reuses previously studied incidents in its exploratory design. This experiment supplies no new qualifying chronological test on an intact incident. [Current candidate and decision history](../../CURRENT.md)
