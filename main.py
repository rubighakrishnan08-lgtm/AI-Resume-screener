import pandas as pd

df= pd.read_csv("data/Resume.csv")
# print(df.head())
# print(df.columns)
# print(df.shape)

# print(df.isnull().sum())
# print(df["Category"].value_counts())
# print(df["Category"].nunique())
# print(df["Category"].unique())
# print(df["Resume_str"][0])


import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "src")))

from src.preprocessing import clean_resume

df["Clean_Resume"]=df["Resume_str"].apply(clean_resume)

# print(df["Resume_str"][0])
# print("="*80)
# print(df["Clean_Resume"][0])
df.to_csv("data/cleaned_resume.csv", index=False)

# print(df[["Category", "Clean_Resume"]].head())

# print(df.isnull().sum())

# print(df["Category"].value_counts())

# print(df["Category"].nunique())

# print(df["Category"].unique())

job_description = """

Looking for a Machine Learning Engineer

Required Skills

Python

Machine Learning

Deep Learning

TensorFlow

SQL

Git

Pandas

Communication

Problem Solving

"""

from src.embeddings import create_embeddings
job_description = clean_resume(job_description)

resume_vectors = create_embeddings(df["Clean_Resume"].tolist())

job_vector = create_embeddings(
    [job_description]
)

from src.similarity import calculate_similarity
scores = calculate_similarity(
    job_vector,
    resume_vectors
)
df["Match Score"]=scores

ranked_df=df.sort_values(
    by="Match Score",
    ascending=False
)

print(ranked_df[["Category","Match Score"]].head(10))

from src.scoring import calculate_final_score




keywords = [
    "python",
    "machine learning",
    "deep learning",
    "tensorflow",
    "sql",
    "git",
    "pandas"
]



