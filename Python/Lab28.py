import pandas as pd

data = {
    "Emp_ID": [101, 102, 103, 104, 105],
    "Name": ["Aman", "Riya", "Karan", "Neha", "Vikram"],
    "Department": ["IT", "HR", "IT", "Finance", "HR"],
    "Salary": [55000, 48000, 62000, 52000, 46000]
}
df = pd.DataFrame(data)
print(df.to_string(index=False))
print("Shape:", df.shape)
print("Columns:", list(df.columns))
print("First three rows")
print(df.head(3).to_string(index=False))

print("Average salary:", df["Salary"].mean())
print("Highest salary:", df["Salary"].max())
print("Lowest salary:", df["Salary"].min())
df["Bonus"] = df["Salary"] * 0.10
print(df.to_string(index=False))

dept = input("Enter department: ").strip()
matches = df[df["Department"].str.lower() == dept.lower()]
if matches.empty:
    print("No employees found.")
else:
    print(matches.to_string(index=False))
