# Name      : Pukka Chandrashekhar
# Roll No.  : RU-25-11057 (ERP ID)
# Unit      : Unit 5 - Data Manipulation & Visualization using Pandas & Matplotlib
# Question  : 5.1 - End-to-End Sales Data Cleaning & Aggregation
"""
Creates a sales DataFrame (17 rows incl. 2 duplicates and several NaN values),
then: removes duplicates -> imputes missing values (median / mode) ->
computes Total_Sales using Series arithmetic with index alignment ->
filters with loc / iloc -> groupby + agg summaries -> describe().
"""

import os

import numpy as np
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
pd.set_option("display.width", 130)
pd.set_option("display.max_columns", 20)


def build_raw_data():
    data = {
        "Order_ID": [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010, 1011, 1012, 1013, 1014, 1015],
        "Date": ["2026-01-05", "2026-01-12", "2026-01-19", "2026-02-02", "2026-02-09", "2026-02-16", "2026-03-01",
                 "2026-03-08", "2026-03-15", "2026-04-04", "2026-04-11", "2026-04-18", "2026-05-02", "2026-05-09",
                 "2026-05-16"],
        "Region": ["North", "South", "East", "West", np.nan, "South", "East", "North", "West", "South", "North",
                   np.nan, "East", "West", "North"],
        "Category": ["Electronics", "Furniture", "Clothing", "Electronics", "Furniture", np.nan, "Electronics",
                     "Clothing", "Furniture", "Electronics", "Clothing", "Electronics", "Furniture", "Clothing",
                     np.nan],
        "Product": ["Laptop", "Office Chair", "Jacket", "Smartphone", "Bookshelf", "Sofa", "Headphones", "T-Shirt",
                    "Study Desk", "Tablet", "Jeans", "Monitor", "Wardrobe", "Hoodie", "Cupboard"],
        "Units_Sold": [5, 12, 30, 8, np.nan, 3, 25, 40, 7, np.nan, 35, 10, 4, 28, 6],
        "Unit_Price": [55000, 4500, 2200, 30000, 6500, np.nan, 2500, 600, 8000, 22000, 1800, np.nan, 15000, 1500,
                       9000],
    }
    df = pd.DataFrame(data)
    # add 2 intentional duplicate rows
    df = pd.concat([df, df.iloc[[2]], df.iloc[[7]]], ignore_index=True)
    df["Date"] = pd.to_datetime(df["Date"])
    return df


def main():
    df = build_raw_data()
    print("=" * 70, "\nRAW DATA (with NaN values and 2 duplicate rows)\n" + "=" * 70)
    print(df)
    print(f"\nShape: {df.shape} | duplicates: {df.duplicated().sum()}")
    print("\nMissing values per column:\n", df.isna().sum())

    # ---- 1. remove duplicates
    df = df.drop_duplicates().reset_index(drop=True)
    print(f"\n[1] After drop_duplicates -> shape {df.shape}")

    # ---- 2. impute: numeric -> median, categorical -> mode
    for col in ("Units_Sold", "Unit_Price"):
        median = df[col].median()
        df[col] = df[col].fillna(median)
        print(f"[2] {col}: NaN filled with median = {median}")
    for col in ("Region", "Category"):
        mode = df[col].mode()[0]
        df[col] = df[col].fillna(mode)
        print(f"[2] {col}: NaN filled with mode   = {mode}")
    df["Units_Sold"] = df["Units_Sold"].astype(int)
    print("    Remaining NaN values:", int(df.isna().sum().sum()))

    # ---- 3. Total_Sales by Series arithmetic + data alignment (aligned on Order_ID index)
    df = df.set_index("Order_ID", drop=False)
    units = df["Units_Sold"]
    price = df["Unit_Price"]
    df["Total_Sales"] = units * price
    print("\n[3] Total_Sales = Units_Sold * Unit_Price (aligned on Order_ID index)")
    print(df[["Product", "Units_Sold", "Unit_Price", "Total_Sales"]].head())

    # demonstration of alignment with non-matching indexes
    s1 = pd.Series([100, 200, 300], index=[1001, 1002, 1003])
    s2 = pd.Series([10, 20, 30], index=[1002, 1003, 1004])
    print("\n    Alignment demo:  s1 + s2 ->", (s1 + s2).to_dict(), "(non-matching labels give NaN)")
    print("                     s1.add(s2, fill_value=0) ->", s1.add(s2, fill_value=0).to_dict())

    # ---- 4. loc / iloc filtering
    print("\n[4] loc  : sales above Rs. 1,00,000 in the North region")
    print(df.loc[(df["Total_Sales"] > 100000) & (df["Region"] == "North"), ["Order_ID", "Product", "Total_Sales"]])
    print("\n    loc  : orders 1003 to 1006, selected columns")
    print(df.loc[1003:1006, ["Product", "Region", "Total_Sales"]])
    print("\n    iloc : first 3 rows, columns 0-4")
    print(df.iloc[:3, 0:5])
    print("\n    iloc : last 2 rows, selected column positions [4, 5, 7]")
    print(df.iloc[-2:, [4, 5, 7]])

    # ---- 5. groupby + agg
    print("\n[5] Sales summary by Region")
    by_region = df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]).round(2)
    print(by_region)
    print("\n    Sales summary by Category")
    by_category = df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]).round(2)
    print(by_category)
    print("\n    Region x Category (multiple aggregations)")
    print(df.groupby(["Region", "Category"]).agg(Total=("Total_Sales", "sum"), Avg_Units=("Units_Sold", "mean"),
                                                 Orders=("Order_ID", "count")).round(2))

    # ---- 6. describe
    print("\n[6] describe() of numeric columns")
    print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe().round(2))

    out = os.path.join(BASE_DIR, "sales_cleaned.csv")
    df.reset_index(drop=True).to_csv(out, index=False)
    print(f"\nCleaned data saved to {os.path.basename(out)}")


if __name__ == "__main__":
    main()
