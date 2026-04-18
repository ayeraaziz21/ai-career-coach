import pandas as pd
import os

XLSX_PATH = os.path.join(os.path.dirname(__file__), "career_dataset.xlsx")

df = pd.read_excel(XLSX_PATH)

print("COLUMNS:")
print(df.columns.tolist())

print("\nFIRST 5 ROWS:")
print(df.head())

print("\nUNIQUE CAREER LABELS:")
print(df["Recommended Career"].unique().tolist())

print("\nDATASET SHAPE:")
print(df.shape)
