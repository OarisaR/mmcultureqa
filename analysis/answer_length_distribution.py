
import sys
import matplotlib.pyplot as plt
import pandas as pd

sys.path.insert(0, "/kaggle/working/mmcultureqa")
from lab.common import load_data

# Load training data
df = load_data(split="train")

# Calculate answer word counts
df["a_words"] = df["answer"].str.split().str.len()

# Frequency table
print("--- ANSWER LENGTH FREQUENCY ---")
print(df["a_words"].value_counts().sort_index())

# Group lengths into meaningful categories
bins = [0, 1, 2, 5, 10, float("inf")]
labels = ["1 word", "2 words", "3–5 words", "6–10 words", "More than 10"]

df["length_group"] = pd.cut(
    df["a_words"],
    bins=bins,
    labels=labels
)

print("\n--- ANSWER LENGTH GROUPS ---")
print(df["length_group"].value_counts(sort=False))

# Plot histogram
plt.figure(figsize=(9, 5))
plt.hist(df["a_words"], bins=range(1, df["a_words"].max() + 2),
         edgecolor="black")

plt.xlabel("Answer length (words)")
plt.ylabel("Number of answers")
plt.title("Answer Length Distribution — Bangla Train")
plt.xticks(range(1, df["a_words"].max() + 1))
plt.tight_layout()

plt.savefig(
    "/kaggle/working/mmcultureqa/docs/answer_length_distribution.png",
    dpi=300
)

plt.show()
