from pathlib import Path
import pandas as pd

file = Path(__file__).with_name("campus_sales.csv")
df = pd.read_csv(file)
print(df.to_string(index=False))

def summary(col):
    print(col)
    print("Mean:", df[col].mean())
    print("Maximum:", df[col].max())
    print("Minimum:", df[col].min())

summary("Units_Sold")
summary("Revenue")
col = input("Choose Units_Sold or Revenue: ").strip().title()
if col in ["Units_Sold", "Revenue"]:
    summary(col)
    print("Highest record")
    print(df.loc[df[col].idxmax()].to_string())
    print("Lowest record")
    print(df.loc[df[col].idxmin()].to_string())
else:
    print("Invalid column.")
