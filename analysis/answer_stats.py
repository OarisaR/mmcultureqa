
import sys
sys.path.insert(0, "/kaggle/working/mmcultureqa")

from lab.common import load_data

# Load Bangla training data
df = load_data(split="train")

print("Dataset shape:", df.shape)
print("Total rows:", len(df))

# Calculate question and answer lengths
df["q_words"] = df["question"].str.split().str.len()
df["a_words"] = df["answer"].str.split().str.len()
df["a_chars"] = df["answer"].str.len()

# Descriptive statistics
print("\n--- LENGTH STATISTICS ---")
print(df[["q_words", "a_words", "a_chars"]].describe().round(2))

# Language and digit composition
print("\n--- ANSWER CHARACTER COMPOSITION ---")

patterns = {
    "Bangla letters": r"[\u0980-\u09FF]",
    "English letters": r"[A-Za-z]",
    "Bangla digits": r"[০-৯]",
    "English digits": r"[0-9]"
}

for label, pattern in patterns.items():
    proportion = df["answer"].str.contains(pattern, na=False).mean()
    print(f"{label}: {proportion:.3f}")

# Most frequent answers
print("\n--- TOP 20 MOST COMMON ANSWERS ---")
print(df["answer"].value_counts().head(20))

# Unique answers
print("\n--- ANSWER VOCABULARY ---")
print("Distinct answers:", df["answer"].nunique())
print("Total answers:", len(df))
