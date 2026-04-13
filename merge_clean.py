import pandas as pd

print("Loading datasets...")

ceas = pd.read_csv("CEAS-08.csv", encoding="latin1")
ling = pd.read_csv("Ling.csv", encoding="latin1")
trec = pd.read_csv("TREC_07.csv", encoding="latin1")

print("CEAS rows:", len(ceas))
print("LING rows:", len(ling))
print("TREC rows:", len(trec))

# -----------------------------
# KEEP ONLY REQUIRED COLUMNS
# -----------------------------

ceas = ceas[['text','label']]
ling = ling[['text','label']]
trec = trec[['text','label']]

# -----------------------------
# MERGE DATASETS
# -----------------------------

dataset = pd.concat([ceas, ling, trec], ignore_index=True)

print("Rows after merge:", len(dataset))

# -----------------------------
# CLEAN DATA
# -----------------------------

dataset.dropna(subset=['text','label'], inplace=True)

dataset.drop_duplicates(subset=['text'], inplace=True)

print("Rows after cleaning:", len(dataset))

# -----------------------------
# SHUFFLE DATASET
# -----------------------------

dataset = dataset.sample(frac=1, random_state=42)

# -----------------------------
# SAVE DATASET
# -----------------------------

dataset.to_csv("combined_phishing_dataset.csv", index=False)

print("Dataset saved successfully")