## 2026-12-13, Bangla dev, answer statistics

- The Bangla dev split contains 997 question-answer pairs.
- Answers are generally very short: the mean answer length is 1.8 words, while the median is just 1 word.
- 75% of answers contain no more than 2 words. However, a small number of longer answers extend up to 14 words.
- The median answer length is 6 characters, and 75% of answers contain no more than 12 characters.
- Most answers contain Bangla letters (91.6%). A smaller proportion contain English letters (7.1%). Bangla and English digits appear in 11.7% and 2.4% of answers, respectively. These categories may overlap.
- There are 646 distinct answers among 997 examples, indicating considerable answer diversity.
- The most frequent answer is "লুঙ্গি" (48 occurrences), followed by "২" (25), "লাল" (23), and "৩" (20).
- Overall, the dataset is predominantly composed of short Bangla answers, but also includes numerical answers, occasional English text, and a diverse answer vocabulary.

**Initial implication:** Models should prioritize concise answers and accurate visual grounding rather than generating lengthy explanations. Further analysis is needed to understand question types, answer distributions, and the relationship between question wording and answer length.
## 2026-12-13 — Bangla train — Answer statistics

- The training split contains 9,715 question-answer pairs.
- Questions have an average length of 17.05 words and a median length of 17 words.
- Answers are generally short, with a mean of 1.89 words and a median of 1 word.
- 75% of answers contain no more than 2 words.
- The maximum answer length is 16 words and 107 characters.
- 93.0% of answers contain Bangla letters, while 5.8% contain English letters.
- Bangla digits appear in 14.1% of answers, and English digits appear in 2.9%. These categories can overlap.
- There are 4,190 distinct exact answer strings among 9,715 examples.
- The 20 most frequent answer strings account for approximately 24.5% of all answers.
- Numerical answers are particularly frequent. The most common answer is `২` (418 occurrences), followed by `৩` (249 occurrences).
- Other frequent answer categories include colours, directions, and objects.

**Initial implications:**
- The dataset predominantly follows a short-answer visual QA format.
- Models need to generate concise answers and correctly ground them in visual information.
- Numerical answers and different numeral scripts deserve attention.
- The answer vocabulary is diverse despite a concentration of frequent answers.


### Answer-length distribution — Bangla train

- 5,586 answers (57.5%) contain exactly one word.
- 1,784 answers (18.4%) contain exactly two words.
- 2,089 answers (21.5%) contain 3–5 words.
- 216 answers (2.2%) contain 6–10 words.
- Only 40 answers (0.4%) contain more than 10 words.
- Overall, 75.9% of answers contain one or two words, while 97.4% contain five words or fewer.

**Interpretation:** The training dataset is strongly concentrated around short answers. One-word answers form the largest category, and answers longer than five words are uncommon. However, answer length alone does not indicate the difficulty of the visual reasoning required.

### Question statistics — Bangla train

- Total questions: 9,715.
- Mean question length: 17.05 words.
- Median question length: 17 words.
- Mean character length: 107.52.
- Minimum and maximum question lengths: 4 and 46 words.

**Common question patterns:**

- The most frequent opening word is "ছবিতে" (1,157 occurrences), followed by "ছবির" (709).
- Common opening phrases include "ছবিতে দৃশ্যমান" (175), "ছবির নিচের" (145), and "ছবির সামনের" (85).
- Other frequent openings refer to spatial positions, objects, and parts of buildings or scenes.

**Interpretation:**

The questions are generally long and descriptive. They frequently refer to objects and their spatial relationships within an image. Recurring patterns suggest that the dataset involves object identification, attribute recognition, spatial reasoning, and scene understanding.

Only one exact question appears more than once in the displayed frequency results. However, exact-question uniqueness does not establish semantic uniqueness.
