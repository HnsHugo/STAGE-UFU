"""Check and plot the dated Bitcoin exchange-flow series."""

from csv import DictReader
from datetime import date, timedelta
from math import isclose, isfinite
from pathlib import Path
from statistics import mean

from matplotlib import dates as mdates
from matplotlib import pyplot as plt
from matplotlib.ticker import FuncFormatter


def main():
    results = Path(__file__).resolve().parent / "results"
    with (results / "flux-quotidiens.csv").open(newline="") as source:
        rows = list(DictReader(source))
    event_date = date(2026, 7, 30)
    days = [date.fromisoformat(row["date_utc"]) for row in rows]
    if days != [event_date + timedelta(days=n) for n in range(-30, 31)]:
        raise ValueError("Expected all 61 calendar days around the advisory")
    inflows = []
    for row in rows:
        incoming, outgoing, net = (
            float(row[key]) for key in ("entrees_btc", "sorties_btc", "flux_net_btc")
        )
        if not all(isfinite(v) for v in (incoming, outgoing, net)):
            raise ValueError(f"Missing or invalid flow on {row['date_utc']}")
        if min(incoming, outgoing) < 0 or not isclose(incoming - outgoing, net, abs_tol=1e-7):
            raise ValueError(f"Inconsistent flows on {row['date_utc']}")
        inflows.append(incoming)

    index = days.index(event_date)
    pre, post = mean(inflows[:index]), mean(inflows[index + 1 :])
    print(f"Before {pre:.2f} BTC/day, after {post:.2f} BTC/day, change {(post / pre - 1):+.2%}")
    print(f"Advisory day {inflows[index]:.2f} BTC")

    fig, axis = plt.subplots(figsize=(9.2, 4.1), layout="constrained")
    axis.set_axisbelow(True)
    axis.grid(axis="y", color="#e1e6ee")
    axis.spines[["top", "right"]].set_visible(False)
    axis.plot(days, inflows, color="#385a80", linewidth=1.55, label="Entrées journalières")
    axis.hlines(
        [pre, post], [days[0], days[index + 1]], [days[index - 1], days[-1]],
        color="#ad6628", linewidth=2, label="Moyenne sur 30 jours",
    )
    axis.axvline(event_date, color="#555b62", linestyle="--", linewidth=1, label="Alerte Coldcard")
    axis.scatter([event_date], [inflows[index]], color="#385a80", s=25, zorder=3)
    axis.set_title(
        "Entrées de BTC vers les exchanges autour de l’alerte Coldcard",
        loc="left", fontweight="bold",
    )
    axis.set_ylabel("BTC par jour")
    axis.set_xlabel("Date UTC en 2026")
    axis.set_ylim(0, 52_000)
    axis.set_xticks([days[0], date(2026, 7, 15), event_date, date(2026, 8, 14), days[-1]])
    axis.xaxis.set_major_formatter(mdates.DateFormatter("%d/%m"))
    axis.yaxis.set_major_formatter(FuncFormatter(lambda value, _: f"{value:,.0f}".replace(",", " ")))
    axis.legend(frameon=False, loc="upper left", ncol=3)
    fig.savefig(results / "flux-exchanges.png", dpi=180)
    plt.close(fig)


if __name__ == "__main__":
    main()
