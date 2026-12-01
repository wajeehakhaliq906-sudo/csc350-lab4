'''import pandas as pd
df = pd.read_csv("sales.csv")
print(df.shape)
print(df["city"].nunique())
print(df.describe().loc[["mean","max"]].round(1))'''
# =======================================
#                Task 1
# =======================================
import pandas as pd
print("\nTask 1\n")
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
print(df["product"].nunique())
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
# =======================================
#                Task 3 
# =======================================

# =======================================
#                Task 3 
# =======================================