import pandas as pd

data = {
    "Name": ["Arunoda", "Nimal"],
    "Marks": [85,70]
}

df = pd.DataFrame(data)

print(df)
print("Average:", df["Marks"].mean())
print("Max:", df["Marks"].max())
print("Min:", df["Marks"].min())