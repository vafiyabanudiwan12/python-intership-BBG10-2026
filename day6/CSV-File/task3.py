import pandas as pd

df = pd.read_csv("marks.csv")

# Calculate average Maths marks
average = df["Maths"].mean()

print("Average Maths Marks:", average)

# Find topper using idxmax()
topper_index = df["Maths"].idxmax()

topper = df.loc[topper_index]

print("Maths Topper:")
print("Name:", topper["Student"])
print("Marks:", topper["Maths"])