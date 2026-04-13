import pandas as pd

# ===============================
# LOAD DATASETS
# ===============================

print("Loading datasets...")

ceas = pd.read_csv("CEAS-08.csv")
ling = pd.read_csv("Ling.csv")
trec = pd.read_csv("TREC_07.csv")

print("CEAS rows:", len(ceas))
print("Ling rows:", len(ling))
print("TREC rows:", len(trec))

# ===============================
# MERGE DATASETS
# ===============================

print("\nMerging datasets...")

dataset = pd.concat([ceas, ling, trec], ignore_index=True)

print("Total rows after merge:", len(dataset))

# ===============================
# REMOVE EMPTY ROWS
# ===============================

dataset.dropna(inplace=True)

print("Rows after removing empty values:", len(dataset))

# ===============================
# REMOVE DUPLICATES
# ===============================

dataset.drop_duplicates(subset=["text"], inplace=True)

print("Rows after removing duplicates:", len(dataset))

# ===============================
# SHUFFLE DATASET
# ===============================

dataset = dataset.sample(frac=1, random_state=42)

# ===============================
# SAVE COMBINED DATASET
# ===============================

dataset.to_csv("combined_phishing_dataset.csv", index=False)

print("\nDataset merged and saved successfully!")
print("Final dataset size:", len(dataset))