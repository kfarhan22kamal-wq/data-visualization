"""
visualize.py
------------
Generates every chart used in the Superstore data-visualization story.
Each function saves a single, purposeful chart designed to answer a
specific business question rather than just "show the data."
"""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import pandas as pd

sns.set_theme(style="whitegrid", font_scale=1.0)
BRAND = {
    "primary": "#1565C0", "profit": "#2E7D32", "loss": "#C62828",
    "accent": "#F9A825", "muted": "#78909C",
}
CATEGORY_COLORS = {"Technology": "#1565C0", "Furniture": "#F9A825", "Office Supplies": "#2E7D32"}


def _currency_axis(ax, axis="y"):
    fmt = mticker.FuncFormatter(lambda x, _: f"${x/1000:,.0f}K" if abs(x) >= 1000 else f"${x:,.0f}")
    (ax.yaxis if axis == "y" else ax.xaxis).set_major_formatter(fmt)


def plot_sales_profit_trend(monthly: pd.DataFrame, out_path):
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(monthly["Order Month"], monthly["Sales"], color=BRAND["primary"], linewidth=2, label="Sales")
    ax2 = ax.twinx()
    ax2.plot(monthly["Order Month"], monthly["Profit"], color=BRAND["profit"], linewidth=2, linestyle="--", label="Profit")
    ax.set_title("Monthly Sales & Profit Trend (2015–2018)", fontsize=14, fontweight="bold")
    ax.set_ylabel("Sales ($)", color=BRAND["primary"])
    ax2.set_ylabel("Profit ($)", color=BRAND["profit"])
    _currency_axis(ax)
    _currency_axis(ax2)
    fig.legend(loc="upper left", bbox_to_anchor=(0.08, 0.95))
    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close()


def plot_category_sales_profit(cat_df: pd.DataFrame, out_path):
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))
    colors = [CATEGORY_COLORS.get(c, BRAND["muted"]) for c in cat_df["Category"]]

    axes[0].bar(cat_df["Category"], cat_df["Sales"], color=colors)
    axes[0].set_title("Total Sales by Category")
    _currency_axis(axes[0])

    axes[1].bar(cat_df["Category"], cat_df["Profit"], color=colors)
    axes[1].set_title("Total Profit by Category")
    _currency_axis(axes[1])

    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close()


def plot_subcategory_profit(subcat_df: pd.DataFrame, out_path):
    fig, ax = plt.subplots(figsize=(8, 7))
    colors = [BRAND["loss"] if v < 0 else BRAND["profit"] for v in subcat_df["Profit"]]
    ax.barh(subcat_df["Sub-Category"], subcat_df["Profit"], color=colors)
    ax.axvline(0, color="black", linewidth=0.8)
    ax.set_title("Profit by Sub-Category — Where Are We Losing Money?", fontsize=13, fontweight="bold")
    _currency_axis(ax, axis="x")
    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close()


def plot_region_performance(region_df: pd.DataFrame, out_path):
    fig, ax = plt.subplots(figsize=(7, 4.5))
    x = range(len(region_df))
    width = 0.35
    ax.bar([i - width/2 for i in x], region_df["Sales"], width, label="Sales", color=BRAND["primary"])
    ax.bar([i + width/2 for i in x], region_df["Profit"], width, label="Profit", color=BRAND["profit"])
    ax.set_xticks(list(x))
    ax.set_xticklabels(region_df["Region"])
    ax.set_title("Sales vs Profit by Region")
    ax.legend()
    _currency_axis(ax)
    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close()


def plot_discount_vs_profit(disc_df: pd.DataFrame, out_path):
    fig, ax = plt.subplots(figsize=(8, 5))
    for cat, color in CATEGORY_COLORS.items():
        subset = disc_df[disc_df["Category"] == cat]
        ax.scatter(subset["Discount"], subset["Profit Margin"], s=14, alpha=0.4, color=color, label=cat)
    ax.axhline(0, color="black", linewidth=0.8)
    ax.set_title("Discount vs Profit Margin — The Hidden Cost of Discounting", fontsize=13, fontweight="bold")
    ax.set_xlabel("Discount Rate")
    ax.set_ylabel("Profit Margin")
    ax.legend()
    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close()


def plot_segment_breakdown(segment_df: pd.DataFrame, out_path):
    fig, ax = plt.subplots(figsize=(6, 6))
    colors = [BRAND["primary"], BRAND["accent"], BRAND["profit"]]
    wedges, texts, autotexts = ax.pie(
        segment_df["Sales"], labels=segment_df["Segment"], autopct="%1.1f%%",
        colors=colors, startangle=90, wedgeprops={"edgecolor": "white", "linewidth": 1.5}
    )
    ax.set_title("Sales Share by Customer Segment", fontsize=13, fontweight="bold")
    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close()


def plot_top_products(df: pd.DataFrame, out_path, n=10):
    top = df.groupby("Product Name")["Sales"].sum().sort_values(ascending=False).head(n)
    fig, ax = plt.subplots(figsize=(9, 6))
    ax.barh(top.index[::-1], top.values[::-1], color=BRAND["primary"])
    ax.set_title(f"Top {n} Products by Sales", fontsize=13, fontweight="bold")
    _currency_axis(ax, axis="x")
    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close()


def plot_shipmode_distribution(df: pd.DataFrame, out_path):
    fig, ax = plt.subplots(figsize=(7, 4.5))
    order = df["Ship Mode"].value_counts().index
    sns.countplot(data=df, y="Ship Mode", order=order, color=BRAND["primary"], ax=ax)
    ax.set_title("Order Volume by Ship Mode")
    ax.set_xlabel("Number of Orders")
    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close()
