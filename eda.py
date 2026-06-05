import pandas as pd
import matplotlib.pyplot as plt

# =========================
# LOAD DATA
# =========================
df = pd.read_csv("nyt_data.csv")

print("Shape:", df.shape)
print(df.head())

# =========================
# CLEAN DATA
# =========================
df["date"] = pd.to_datetime(df["date"], errors="coerce")

print("\nMissing values:\n", df.isnull().sum())

df["section"] = df["section"].fillna("unknown")
df["author"] = df["author"].fillna("unknown")

# =========================
# FIXED DATE COLUMN
# =========================
df["date_only"] = df["date"].dt.date
daily_counts = df.groupby("date_only").size()

# =========================
# PLOT 1: TIME SERIES
# =========================
plt.figure()
daily_counts.plot()
plt.title("Articles Over Time")
plt.xlabel("Date")
plt.ylabel("Number of Articles")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("articles_over_time.png", dpi=300, bbox_inches="tight")
plt.show()

# =========================
# PLOT 2: SECTIONS
# =========================
section_counts = df["section"].value_counts()

print("\nTop Sections:\n", section_counts)

plt.figure()
section_counts.head(10).plot(kind="bar")
plt.title("Top News Sections")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("top_sections.png", dpi=300, bbox_inches="tight")
plt.show()

# =========================
# PLOT 3: AUTHORS
# =========================
author_counts = df["author"].value_counts().head(10)

print("\nTop Authors:\n", author_counts)

plt.figure()
author_counts.plot(kind="bar")
plt.title("Top Authors")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("top_authors.png", dpi=300, bbox_inches="tight")
plt.show()

# =========================
# PLOT 4: WORD COUNT
# =========================
df["word_count"] = pd.to_numeric(df["word_count"], errors="coerce")

plt.figure()
df["word_count"].dropna().hist(bins=20)
plt.title("Article Length Distribution")
plt.xlabel("Word Count")
plt.ylabel("Frequency")
plt.tight_layout()

plt.savefig("word_count_distribution.png", dpi=300, bbox_inches="tight")
plt.show()

# =========================
# SOURCE ANALYSIS
# =========================
source_counts = df["source"].value_counts()

print("\nSource Counts:\n", source_counts)

# SAVE CLEANED DATA
# =========================
df.to_csv("nyt_data_cleaned.csv", index=False)
print("Cleaned data saved as nyt_data_cleaned.csv")