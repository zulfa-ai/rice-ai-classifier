import pandas as pd
from scipy.io import arff

# Load the ARFF dataset
data, meta = arff.loadarff("data/Rice_Cammeo_Osmancik.arff")

df = pd.DataFrame(data)

# Decode byte strings (ARFF stores strings as bytes)
for col in df.columns:
    if df[col].dtype == object:
        df[col] = df[col].str.decode("utf-8")

print("First 5 rows:")
print(df.head())

print("\nDataset shape:")
print(df.shape)

print("\nMissing values:")
print(df.isnull().sum())
