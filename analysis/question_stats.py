import sys
sys.path.insert(0, "/kaggle/working/mmcultureqa")

from lab.common import load_data

df = load_data(split="train")

# Question length
df["q_words"] = df["question"].str.split().str.len()
df["q_chars"] = df["question"].str.len()

print("Dataset shape:", df.shape)
print("Total questions:", len(df))

print("\n--- QUESTION LENGTH STATISTICS ---")
print(df[["q_words", "q_chars"]].describe().round(2))

# Most common first words
df["first_word"] = df["question"].str.split().str[0]

print("\n--- TOP 20 QUESTION OPENING WORDS ---")
print(df["first_word"].value_counts().head(20))

# Most common first two words
df["first_two_words"] = df["question"].str.split().str[:2].str.join(" ")

print("\n--- TOP 20 QUESTION OPENING PHRASES ---")
print(df["first_two_words"].value_counts().head(20))

# Most frequent exact questions
print("\n--- TOP 20 MOST COMMON QUESTIONS ---")
print(df["question"].value_counts().head(20))
