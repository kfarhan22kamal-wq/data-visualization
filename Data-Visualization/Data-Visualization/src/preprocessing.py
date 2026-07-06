"""
preprocessing.py
-----------------
Loads and prepares the Sample Superstore dataset for analysis.
"""

import pandas as pd


def load_data(path: str) -> pd.DataFrame:
    df = pd.read_csv(path, parse_dates=["Order Date", "Ship Date"])
    df["Order Year"] = df["Order Date"].dt.year
    df["Order Month"] = df["Order Date"].dt.to_period("M").astype(str)
    df["Ship Days"] = (df["Ship Date"] - df["Order Date"]).dt.days
    df["Profit Margin"] = df["Profit"] / df["Sales"]
    return df


def monthly_sales_profit(df: pd.DataFrame) -> pd.DataFrame:
    monthly = df.groupby("Order Month").agg(
        Sales=("Sales", "sum"), Profit=("Profit", "sum")
    ).reset_index()
    monthly["Order Month"] = pd.to_datetime(monthly["Order Month"])
    return monthly.sort_values("Order Month")


def category_summary(df: pd.DataFrame) -> pd.DataFrame:
    return df.groupby("Category").agg(
        Sales=("Sales", "sum"), Profit=("Profit", "sum"), Orders=("Order ID", "nunique")
    ).reset_index().sort_values("Sales", ascending=False)


def subcategory_summary(df: pd.DataFrame) -> pd.DataFrame:
    return df.groupby("Sub-Category").agg(
        Sales=("Sales", "sum"), Profit=("Profit", "sum")
    ).reset_index().sort_values("Profit")


def region_summary(df: pd.DataFrame) -> pd.DataFrame:
    return df.groupby("Region").agg(
        Sales=("Sales", "sum"), Profit=("Profit", "sum")
    ).reset_index().sort_values("Sales", ascending=False)


def segment_summary(df: pd.DataFrame) -> pd.DataFrame:
    return df.groupby("Segment").agg(
        Sales=("Sales", "sum"), Profit=("Profit", "sum"), Orders=("Order ID", "nunique")
    ).reset_index()


def discount_profit_data(df: pd.DataFrame) -> pd.DataFrame:
    return df[["Discount", "Profit Margin", "Category"]].copy()


if __name__ == "__main__":
    data = load_data("data/superstore.csv")
    print(data.shape)
    print(data[["Order Date", "Sales", "Profit", "Profit Margin"]].head())
