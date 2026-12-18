from pathlib import Path
import pandas as pd

file = Path(__file__).with_name("sales_data.csv")
df = pd.read_csv(file)
print(df.to_string(index=False))
print("Shape:", df.shape)
print("First five rows")
print(df.head().to_string(index=False))

min_amt = float(input("Minimum amount: "))
sales = df[df["Amount"] >= min_amt]
print(sales.to_string(index=False))
print("Matching transactions:", len(sales))

city = input("City: ").strip().title()
matches = df[(df["City"] == city) & (df["Amount"] >= min_amt)]
print(matches.to_string(index=False))
print("Matching transactions:", len(matches))
