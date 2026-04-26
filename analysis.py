import pandas as pd

df = pd.read_csv("housing.csv")

print(df)
print("Average price:", df["Price"].mean())
print("Average size:", df["SquareMeters"].mean())
