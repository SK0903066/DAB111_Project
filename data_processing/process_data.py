# Step 2: clean the raw data (remove missing values and fix the data types)
import os
import pandas as pd

folder = os.path.dirname(__file__)
input_file = os.path.join(folder, "..", "data_collection", "penguins_raw.csv")
output_file = os.path.join(folder, "penguins_clean.csv")

df = pd.read_csv(input_file)
rows_before = len(df)

# remove rows that have missing values
df = df.dropna()

# these columns should be whole numbers
df["flipper_length_mm"] = df["flipper_length_mm"].astype(int)
df["body_mass_g"] = df["body_mass_g"].astype(int)
df["year"] = df["year"].astype(int)

df.to_csv(output_file, index=False)
print("Rows before:", rows_before, "- rows after:", len(df))
