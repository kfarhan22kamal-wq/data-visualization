"""
run_all.py
----------
Generates the complete Superstore data visualization story: loads the
data, computes all summaries, and saves every chart to outputs/.

Usage:
    python run_all.py
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

from preprocessing import (
    load_data, monthly_sales_profit, category_summary, subcategory_summary,
    region_summary, segment_summary, discount_profit_data,
)
import visualize as viz

DATA_PATH = os.path.join(os.path.dirname(__file__), "data", "superstore.csv")
OUT_DIR = os.path.join(os.path.dirname(__file__), "outputs")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)

    print("Loading data...")
    df = load_data(DATA_PATH)
    print(f"  {len(df):,} orders from {df['Order Date'].min().date()} to {df['Order Date'].max().date()}")

    print("Computing summaries...")
    monthly = monthly_sales_profit(df)
    cat = category_summary(df)
    subcat = subcategory_summary(df)
    region = region_summary(df)
    segment = segment_summary(df)
    disc = discount_profit_data(df)

    print("Generating charts...")
    viz.plot_sales_profit_trend(monthly, os.path.join(OUT_DIR, "01_sales_profit_trend.png"))
    viz.plot_category_sales_profit(cat, os.path.join(OUT_DIR, "02_category_sales_profit.png"))
    viz.plot_subcategory_profit(subcat, os.path.join(OUT_DIR, "03_subcategory_profit.png"))
    viz.plot_region_performance(region, os.path.join(OUT_DIR, "04_region_performance.png"))
    viz.plot_discount_vs_profit(disc, os.path.join(OUT_DIR, "05_discount_vs_profit.png"))
    viz.plot_segment_breakdown(segment, os.path.join(OUT_DIR, "06_segment_breakdown.png"))
    viz.plot_top_products(df, os.path.join(OUT_DIR, "07_top_products.png"))
    viz.plot_shipmode_distribution(df, os.path.join(OUT_DIR, "08_shipmode_distribution.png"))
    print(f"  Charts saved to {OUT_DIR}/")

    print("\nKey figures:")
    print(f"  Total Sales:  ${df['Sales'].sum():,.0f}")
    print(f"  Total Profit: ${df['Profit'].sum():,.0f}")
    print(f"  Overall Margin: {df['Profit'].sum() / df['Sales'].sum():.1%}")
    worst = subcat.iloc[0]
    print(f"  Least profitable sub-category: {worst['Sub-Category']} (${worst['Profit']:,.0f})")
    best_region = region.iloc[0]
    print(f"  Top region by sales: {best_region['Region']} (${best_region['Sales']:,.0f})")

    print("\nDone.")


if __name__ == "__main__":
    main()
