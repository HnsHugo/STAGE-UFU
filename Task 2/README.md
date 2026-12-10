# Task 2 — Bitcoin incident source-address analysis

Task 2 reconstructs documented Bitcoin incident payments and tests whether address history helps classify source-cohort membership. A source is an address associated with the documented payments under that cohort's rules. The tests measure that operational label. Hardware device identity and individual compromise require separate evidence.

## Results to understand first

| Question | Evidence |
| --- | --- |
| How were the Coldcard sources selected and studied? | [Source-address report](source_address_study/README.md) and [five-page PDF](source_address_study/source_address_study.pdf). The frozen test achieved membership F1 of 0.989796 on 234 held-out observations from the same incident. |
| How did the frozen Coldcard model transfer to CryptoBilis? | [Frozen transfer report](research/external_cases/cryptobilis_frozen_transfer_20261104_215520/README.md) and [article supplement](source_transfer_study_20261104/README.md). The model retrieved 57 of 122 sources with two false alerts on the eligible observations. |
| What was tested across Coldcard, CryptoBilis, Bitfinex and BTCPay? | [Experiment registry](research/external_cases/source-membership-experiments/README.md), [four-incident comparison](research/external_cases/source-membership-experiments/experiments/2026-12-04-classifier-comparison-f83609709800/README.md), and [current candidate](research/external_cases/source-membership-experiments/CURRENT.md). |
| Where are the incident amounts and downstream movements? | [Coldcard financial analysis](research/coldcard/case_flows_20261015/CASE_FLOWS.md). |
| Where is the study of hardware signing and exchange flows? | [Task 3](../Task%203/README.md). |

## The main learning path

1. [Case study and fund flows](part_1_case_study/README.md)
2. [Dataset and features](part_2_dataset/README.md)
3. [Interpretable classifiers](part_3_classifier/README.md)
4. [Validation and limitations](part_4_validation/README.md)
5. [Additional cases and generalization](part_5_cross_case/README.md)

## Where things live

| Location | Contents |
| --- | --- |
| [Research](research/README.md) | Coldcard and external incident reports, code, and saved experiments |
| [Supplementary benchmarks](supplementary/README.md) | Elliptic++, Real-CATS, and the earlier wallet-storage pilot |
| [Reproducibility](REPRODUCIBILITY.md) and [data access](DATA_ACCESS.md) | Commands, dependency versions, and where to obtain inputs |
| [Verification](verification/README.md) | Checkpoints and execution checks |
| [Model guide](docs/MODEL_GUIDE.md) and [glossary](docs/GLOSSARY.md) | Model targets and terminology |
| [Migration guide](docs/MIGRATION.md) | Earlier folder names and their locations |

## Historical collection progress

The [previous Task 2 index](https://github.com/HnsHugo/STAGE-UFU/blob/0aec054633dd25f01e1a281e2f4b1384c023db84/Task%202/README.md#historical-collection-progress) preserves the dated acquisition summaries and links that used to be on this page. Use [Project status](PROJECT_STATUS.md) and [Alignment](ALIGNMENT.md) as dated research records, and the [experiment registry](research/external_cases/source-membership-experiments/README.md) for the comparative results.

## Quick checks

Run from the repository root.

```sh
python "Task 2/check_repository.py"
python "Task 2/run_demo.py"
```

The repository check validates documentation links, Python syntax and preserved artifact digests. The offline demo describes the saved results and reports missing data inputs.
