'''import pandas as pd
df = pd.read_csv("sales.csv")
print(df.shape)
print(df["city"].nunique())
print(df.describe().loc[["mean","max"]].round(1))'''
#Task 1
import pandas as pd
print("\nTask 1\n")
#1a
df = pd.read_csv("sales.csv")
print(df.head())
#1b
print(df.shape)
print(df.columns.tolist)
#1c
print(df.describe().round(1))
#1d
print(df["product"].nunique())
#Task2
print("\nTask 2\n")
#2a
print(df[["product","qty"]].head(3))
#2b
print(df.loc[3,"city"])
#2c
print(df[df["city"] == "Lahore"])
#2d
print(df[(df["category"] == "Electronics") & (df["price"] > 1000)][["product","city","price"]])
#2e
print(df.nlargest(3, "qty")[["product", "qty"]])
