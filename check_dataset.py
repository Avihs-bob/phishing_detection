import pandas as pd

# Load dataset
df = pd.read_csv("clean_phishing_dataset.csv")

print("\n===== DATASET OVERVIEW =====")

print("Total emails:", len(df))
print("\nColumns:", df.columns)

print("\nLabel distribution:")
print(df["label"].value_counts())

print("\nSample emails:\n")
print(df.sample(5))