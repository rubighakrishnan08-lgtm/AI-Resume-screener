import os
import sys
import streamlit as st
import pandas as pd



sys.path.insert(0, os.path.dirname(__file__))



from src.pdf_parser import extract_text
from src.preprocessing import clean_resume
from src.embeddings import create_embeddings
from src.similarity import calculate_similarity
from src.skills import extract_skills


st.set_page_config(
    page_title="AI Resume Screening System",
    page_icon="📄",
    layout="wide"
)



st.title("AI Resume Screening System")

st.caption(
    "Semantic Resume Ranking using Sentence-BERT"
)

st.divider()



st.write(
    """
Welcome to the AI Resume Screening System.

Upload one or more resumes and compare them against a job description.

"""
)

st.divider()



left, right = st.columns([2,1])

with left:

    job_description = st.text_area(

        "Job Description",

        height=250,

        placeholder="Paste the complete Job Description here..."

    )

with right:

    uploaded_files = st.file_uploader(

        "Upload Resume PDFs",

        type=["pdf"],

        accept_multiple_files=True

    )

st.write("")

analyze = st.button(

    "Analyze Resumes",

    use_container_width=True,

    type="primary"

)


if analyze:

    if not job_description.strip():

        st.warning("Please enter a Job Description.")

        st.stop()

    if not uploaded_files:

        st.warning("Please upload at least one PDF resume.")

        st.stop()

    with st.spinner("Analyzing resumes..."):

  
        clean_jd = clean_resume(job_description)


        job_vector = create_embeddings([clean_jd])

        results = []

        
        for file in uploaded_files:

         

            resume_text = extract_text(file)


            clean_resume_text = clean_resume(resume_text)


            skills = extract_skills(clean_resume_text)


            resume_vector = create_embeddings(
                [clean_resume_text]
            )

  

            similarity = calculate_similarity(
                job_vector,
                resume_vector
            )[0]


            results.append({
                "Resume": file.name,
                "Score": round(float(similarity), 4),
                "Skills": ", ".join(skills)
            })

        results_df = pd.DataFrame(results)

        results_df = results_df.sort_values(
            by="Score",
            ascending=False
        )

        results_df.insert(
            0,
            "Rank",
            range(1, len(results_df) + 1)
        )

        st.success(
            f"{len(results_df)} resume(s) analyzed successfully."
        )

        st.divider()

        st.subheader("🏆 Top Candidates")

        st.dataframe(
            results_df,
            use_container_width=True,
            hide_index=True
        )