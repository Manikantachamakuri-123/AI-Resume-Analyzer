# AI Resume Analyzer

An interactive web application built with Python and Streamlit that analyzes PDF resumes against job descriptions and provides useful insights to help candidates improve their resumes.

## Features

- Upload PDF resumes
- Extract resume text
- Compare resumes with job descriptions using TF-IDF and cosine similarity
- Calculate a resume match score
- Identify skills found in the resume
- Detect missing job-related skills
- Generate resume improvement suggestions
- Recommend suitable job roles using rule-based logic
- Estimate experience level using keyword-based detection
- Download a PDF analysis report

## Technologies Used

- Python
- Streamlit
- Scikit-learn
- TF-IDF
- Cosine Similarity
- PyPDF2
- ReportLab

## Installation and Setup

1. Clone this repository:

   ```bash
   git clone YOUR_GITHUB_REPOSITORY_URL
   ```

2. Navigate to the project folder:

   ```bash
   cd AI-RESUME-ANALYZER
   ```

3. Create a virtual environment:

   ```bash
   python -m venv venv
   ```

4. Activate the virtual environment on Windows:

   ```bash
   venv\Scripts\activate
   ```

5. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

6. Run the application:

   ```bash
   python -m streamlit run app.py
   ```

## How It Works

1. Upload a PDF resume.
2. Paste the job description.
3. Click the Analyze Resume button.
4. View the match estimate, detected skills, missing skills, suggestions, job role recommendations and estimated experience level.
5. Download the PDF analysis report.

## Important Notes

- The match score is based on TF-IDF and cosine similarity. It is a text similarity estimate, not an actual ATS score or hiring prediction.
- Skill detection, job role recommendations and experience estimation use keyword-based logic.
- Results may not capture every skill or accurately represent a candidate's experience.

## Author

AI Resume Analyzer Project
## Application Screenshot

![AI Resume Analyzer](resume-analyzer.png)