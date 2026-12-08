import numpy as np

n = int(input("Number of readings: "))
while n < 1:
    n = int(input("Enter a positive number of readings: "))

values = []
for i in range(n):
    values.append(float(input(f"Reading {i + 1}: ")))
readings = np.array(values, dtype=float)

print("Original readings:", readings)
print("Dimensions:", readings.ndim)
print("Shape:", readings.shape)
print("Size:", readings.size)
print("Data type:", readings.dtype)
print("Baseline:", np.zeros(n))

offset = float(input("Offset to add: "))
factor = float(input("Scale factor: "))
print("After adding the offset:", readings + offset)
print("After scaling:", readings * factor)
