# AI Resume Screening System

## Overview

The AI Resume Screening System is a Natural Language Processing (NLP) application that automatically analyzes and ranks resumes based on their semantic similarity to a given Job Description.

The system extracts text from PDF resumes, preprocesses the content, generates semantic embeddings using Sentence-BERT, and computes similarity scores using Cosine Similarity. Candidates are then ranked according to their relevance to the job description.

This project demonstrates practical applications of Machine Learning, NLP, Information Retrieval, and Streamlit-based deployment.

---

## Features

- Upload multiple PDF resumes
- Extract text from PDF documents
- Clean and preprocess resume text
- Generate semantic embeddings using Sentence-BERT
- Compare resumes with a Job Description
- Calculate similarity scores using Cosine Similarity
- Extract technical skills from resumes
- Rank candidates automatically
- Interactive Streamlit dashboard
- Download ranked results (optional future enhancement)

---

## Technologies Used

- Python
- Streamlit
- Pandas
- Sentence Transformers
- Scikit-learn
- PyPDF2
- Hugging Face Transformers

---

## Project Structure

```
AI-Resume-Screening/
│
├── app.py
├── data/
│
├── src/
│   ├── embeddings.py
│   ├── pdf_parser.py
│   ├── preprocessing.py
│   ├── similarity.py
│   ├── skills.py
│   └── scoring.py
│
├── requirements.txt
└── README.md
```

---

## How It Works

1. User enters a Job Description.
2. User uploads one or more PDF resumes.
3. The application extracts text from each resume.
4. Resume text is cleaned and preprocessed.
5. Sentence-BERT converts the Job Description and resumes into embeddings.
6. Cosine Similarity measures the semantic similarity between the Job Description and each resume.
7. Skills are extracted from each resume.
8. Candidates are ranked based on their similarity score.
9. Results are displayed in an interactive dashboard.

---

## Machine Learning Pipeline

```
Resume PDF
      │
      ▼
Text Extraction
      │
      ▼
Text Preprocessing
      │
      ▼
Sentence-BERT Embeddings
      │
      ▼
Cosine Similarity
      │
      ▼
Skill Extraction
      │
      ▼
Candidate Ranking
```

---

## Example Output

| Rank | Resume      | Match Score | Skills                  |
| ---- | ----------- | ----------- | ----------------------- |
| 1    | resume1.pdf | 91.4%       | Python, SQL, TensorFlow |
| 2    | resume2.pdf | 84.8%       | Python, Git             |
| 3    | resume3.pdf | 76.3%       | SQL, Pandas             |

---

## Installation

Clone the repository

```bash
git clone <repository-url>
cd AI-Resume-Screening
```

Create a virtual environment

```bash
python -m venv venv
```

Activate the virtual environment

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app.py
```

---

## Screenshots

Add screenshots of:

- Home Page
- Upload Resume Interface
- Candidate Ranking Table
- Dashboard Metrics
- Score Chart

---

## Future Improvements

- Named Entity Recognition (NER) for skill extraction
- Resume recommendation system
- Experience extraction
- Education extraction
- Resume summary generation
- ATS compatibility score
- Resume parsing using LLMs
- Database integration
- User authentication
- Cloud deployment

---

## Learning Outcomes

This project demonstrates:

- Natural Language Processing
- Sentence Embeddings
- Cosine Similarity
- PDF Parsing
- Text Preprocessing
- Information Retrieval
- Streamlit Deployment
- End-to-End AI Application Development

---

## Author

**Rubigha K A**
"# AI-Resume-screener" 
