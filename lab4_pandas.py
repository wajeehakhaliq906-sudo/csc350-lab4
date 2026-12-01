import pandas as pd
df = pd.read_csv("sales.csv")
print(df.shape)
print(df["city"].nunique())
print(df.describe().loc[["mean","max"]].round(1))
# =======================================
#                Task 1
# =======================================
#import pandas as pd
'''print("\nTask 1\n")
print("\n->1a")
#1a
df = pd.read_csv("sales.csv")
print(df.head())
print("\n->1b")
#1b
print(df.shape)
print(df.columns.tolist())
print("\n->1c")
#1c
print(df.describe().round(1))
print("\n->1d")
#1d
print(df["product"].nunique())'''
# =======================================
#                Task 2
# =======================================
'''print("\nTask 2\n")
print("\n->2a")
#2a
print(df[["product","qty"]].head(3))
print("\n->2b")
#2b
print(df.loc[3,"city"])
print("\n->2c")
#2c
print(df[df["city"] == "Lahore"])
print("\n->2d")
#2d
print(df[(df["category"] == "Electronics") & (df["price"] > 1000)][["product","city","price"]])
print("\n->2e")
#2e
print(df.nlargest(3, "qty")[["product", "qty"]])'''

# =====================================
# TASK 3: ANALYSE THE SHOP
# =====================================

'''print("\n========== TASK 3 ==========")
import pandas as pd
import numpy as np
# 3a: Create revenue column and print total revenue
df["revenue"] = df["qty"] * df["price"]
print("\n3a: Total Revenue")
print(df["revenue"].sum())


# 3b: Calculate total revenue per category
print("\n3b: Total Revenue Per Category")
print(df.groupby("category")["revenue"].sum())


# 3c: Calculate total revenue per city, largest first
print("\n3c: Total Revenue Per City")
print(
    df.groupby("city")["revenue"]
    .sum()
    .sort_values(ascending=False)
)


# 3d: Top 3 products by total quantity sold
print("\n3d: Top 3 Products by Quantity Sold")
print(
    df.groupby("product")["qty"]
    .sum()
    .sort_values(ascending=False)
    .head(3)
)


# 3e: Find the biggest order
print("\n3e: Biggest Order")
print(
    df.loc[
        df["revenue"].idxmax(),
        ["order_id", "product", "revenue"]
    ]
)


# 3f: Create Big and Small column
df["size"] = np.where(
    df["revenue"] >= 3000,
    "Big",
    "Small"
)

print("\n3f: Count of Big and Small Orders")
print(df["size"].value_counts())'''

# =====================================
# TASK 4: CLEAN MESSY DATA
# =====================================

print("\n========== TASK 4 ==========")

# 4a: Read messy CSV file and check missing values
m = pd.read_csv("sales_messy (1).csv")

print("\n4a: Missing Values")
print(m.isna().sum())


# 4b: Remove duplicate rows
m = m.drop_duplicates()


# 4c: Fix city names (remove spaces and use Title Case)
m["city"] = m["city"].str.strip().str.title()


# 4d: Convert qty column into numbers
# Invalid text will become NaN
m["qty"] = pd.to_numeric(m["qty"], errors="coerce")


# 4e: Fill missing price with median
m["price"] = m["price"].fillna(m["price"].median())


# 4f: Drop rows that still have missing values
m = m.dropna()

print("\n4f: Cleaned Data")
print(m)

print("\nFinal Shape")
print(m.shape)


# 4g: Save cleaned data into a new CSV file
m.to_csv("sales_clean.csv", index=False)

print("\nCleaned file saved successfully!")
