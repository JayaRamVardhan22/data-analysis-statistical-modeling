import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("../data/students_data.csv")

# Basic statistics
print("MEAN SCORES:")
print(df[["math_score", "reading_score", "writing_score"]].mean())

print("\nMEDIAN SCORES:")
print(df[["math_score", "reading_score", "writing_score"]].median())

print("\nSTANDARD DEVIATION:")
print(df[["math_score", "reading_score", "writing_score"]].std())

# Correlation analysis
print("\nCORRELATION MATRIX:")
print(df[["math_score", "reading_score", "writing_score"]].corr())

# Simple pattern observation
print("\nAverage scores grouped by gender:")
print(df.groupby("gender").mean(numeric_only=True))

print("\nINSIGHTS & OBSERVATIONS:")

# Insight 1
if df["reading_score"].mean() > df["math_score"].mean():
    print("- Students perform better on average in Reading than Math.")

# Insight 2
if df["writing_score"].mean() > df["math_score"].mean():
    print("- Writing scores are generally higher than Math scores.")

# Insight 3
corr = df[["math_score", "reading_score", "writing_score"]].corr()
if corr.loc["reading_score", "writing_score"] > 0.9:
    print("- Strong positive correlation between Reading and Writing scores.")

# Insight 4
gender_avg = df.groupby("gender").mean(numeric_only=True)
print("- Gender-wise performance comparison:")
print(gender_avg)
