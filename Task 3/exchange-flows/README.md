# Bitcoin exchange inflows around the Coldcard advisory

![Bitcoin exchange inflows in the 30 days before and after 30 July 2026](results/flux-exchanges.png)

The windows use daily UTC observations and treat 30 July as a separate event day. The measure is Coin Metrics' daily `FlowInExNtv`, in BTC, to exchanges covered by the metric. It measures aggregate volume. The unit is BTC, so the series cannot estimate the number of wallet owners who made a transfer.

| Period | Days | Mean inflow, BTC/day |
|---|---:|---:|
| 30 June to 29 July | 30 | 17,685.76 |
| 30 July | 1 | 29,896.31 |
| 31 July to 29 August | 30 | 19,878.39 |

The mean rose **12.40%** between the two 30-day windows. The highest daily inflow was **44,593.21 BTC on 21 August**. These are descriptive market-level changes. Exchange volumes fluctuate for many reasons and the analysis has no unaffected control series or observed wallet-type labels. It cannot attribute the change to the alert or estimate a hardware-wallet-specific response.

## Source and checks

The [analysis CSV](results/flux-quotidiens.csv) contains 61 consecutive days. It is a selected extract of the [public mirror of Coin Metrics data](https://github.com/v29556573-web/Jarvis-briefing/blob/dc1fb7cdb9fa8852a93899aa49d1306e2ec44789/cm_btc_exchange_flows.csv). The mirror commit is fixed. The Coin Metrics archive accessible during analysis ended in May and did not provide this complete window. Inflow and outflow values from the mirror matched the [official archive](https://github.com/coinmetrics/data/blob/master/csv/btc.csv) on all 25 checked overlapping days, 29 April to 23 May 2026. This comparison supports the attribution of the mirror, while the target-period values were retrieved from the mirror alone. The official archive was checked at file object `5e50f336d268e1f3a38e9885b5aaef36de529700`.

Columns are renamed for the French figure and the window is truncated to the 61 days shown. `entrees_btc` is `FlowInExNtv`, `sorties_btc` is `FlowOutExNtv`, and the reported `flux_net_btc` agrees with their difference up to floating-point precision. The extract is attributed to Coin Metrics and follows the [CC BY-NC 4.0 terms stated for the Community archive](https://github.com/coinmetrics/data#license).

## Reproduction

From this directory, run `python plot_flows.py` with Matplotlib installed. The script checks coverage, verifies that gross and net values are consistent, reports the before/after means, then redraws the figure from the included CSV.
