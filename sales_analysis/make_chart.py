"""Draw the main chart: cancelled share by category, Amazon-shipped vs seller-shipped."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

OUT = Path(__file__).parent / "output"


def main():
    data = pd.read_csv(OUT / "cancelled_by_category.csv")
    x = range(len(data))
    fig, ax = plt.subplots(figsize=(8, 4.2))
    for shift, column, label, color in [
        (-0.19, "amazon_cancelled_pct", "Shipped by Amazon", "#2F6FD6"),
        (0.19, "seller_cancelled_pct", "Shipped by the seller", "#D9822B"),
    ]:
        bars = ax.bar([i + shift for i in x], data[column], width=0.35, color=color, label=label)
        ax.bar_label(bars, fmt="%.1f%%", padding=3, fontsize=9)
    ax.set_xticks(list(x), data["category"])
    ax.set_ylabel("Order lines cancelled (%)")
    ax.set_ylim(0, 23)
    ax.set_title("Seller-shipped orders are cancelled more often in every big category", loc="left", fontsize=11)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False, ncol=2, loc="upper left")
    fig.tight_layout()
    fig.savefig(OUT / "cancelled_by_category.png", dpi=150)


if __name__ == "__main__":
    main()
