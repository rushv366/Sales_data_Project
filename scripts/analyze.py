import pandas as pd
import os

print("Current working directory:", os.getcwd())

# Correct path
df = pd.read_csv("data/sales.csv")

print(df.head())
