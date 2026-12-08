import numpy as np

def read_index(prompt):
    while True:
        try:
            index = int(input(prompt))
            if 0 <= index <= 3:
                return index
        except ValueError:
            pass
        print("Choose a whole number from 0 to 3.")

image = np.arange(10, 161, 10).reshape(4, 4)
print("Original image:\n", image, sep="")
print("Shape:", image.shape, " Dimensions:", image.ndim)
print("Corners:", image[0, 0], image[-1, -1])

row = read_index("Row (0-3): ")
col = read_index("Column (0-3): ")
print("Selected pixel:", image[row, col])
strip = read_index("Column to extract (0-3): ")
print("Column values:", image[:, strip])

crop = image[:2, :2].copy()
print("Original crop:\n", crop, sep="")
offset = int(input("Brightness adjustment: "))
crop = np.clip(crop + offset, 0, 255)
print("Adjusted crop:\n", crop, sep="")
print("Original image after editing the crop:\n", image, sep="")

print("Reshaped to 2 by 8:\n", image.reshape(2, 8), sep="")
print("Transpose:\n", image.T, sep="")
flat = image.flatten()
print("Flattened:", flat)
print("Flat shape:", flat.shape)
