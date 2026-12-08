import numpy as np

n = int(input("Number of values: "))
while n < 1:
    n = int(input("Enter a positive number of values: "))

values = []
for i in range(n):
    values.append(float(input(f"Value {i + 1}: ")))
data = np.array(values)

mean = np.mean(data)
std = np.std(data)
print("Values:", data)
print("Count:", data.size)
print(f"Sum: {np.sum(data):.2f}")
print(f"Mean: {mean:.2f}")
print(f"Minimum: {np.min(data):.2f}")
print(f"Maximum: {np.max(data):.2f}")
print(f"Variance: {np.var(data):.2f}")
print(f"Standard deviation: {std:.2f}")

if std < 10:
    print("Low variation: the values stay close to the mean.")
else:
    print("High variation: the values are widely spread out.")

above = data[data > mean]
print("Above the mean:", above)
print("Count above the mean:", above.size)
