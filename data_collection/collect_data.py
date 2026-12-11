# Step 1: get the Palmer Penguins data and save it as a csv file
import os
from palmerpenguins import load_penguins

folder = os.path.dirname(__file__)
output_file = os.path.join(folder, "penguins_raw.csv")

df = load_penguins()
df.to_csv(output_file, index=False)
print("Saved", len(df), "rows to", output_file)
