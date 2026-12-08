
import streamlit as st
from resume_parser import extract_resume_text
from analyzer import analyze_resume, generate_suggestions,recommend_job_roles,detect_experience_level
from report_generator import generate_pdf_report

# Page Configuration
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>

.stApp {
    background: #f4f7fc;
}

.block-container {
    max-width: 1100px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

h1 {
    color: #17365d;
    text-align: center;
    font-weight: 800;
}

h2, h3 {
    color: #17365d;
}

.stButton button {
    background: #2563eb;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 12px 25px;
    font-weight: bold;
    width: 100%;
}

.stButton button:hover {
    background: #1d4ed8;
    color: white;
}

div[data-testid="stMetric"] {
    background: white;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #dce5f2;
    box-shadow: 0 3px 10px rgba(0,0,0,0.05);
}

textarea {
    border-radius: 10px !important;
}

div[data-testid="stFileUploader"] {
    background: white;
    padding: 15px;
    border-radius: 10px;
}

div[data-testid="stAlert"] {
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

# Main Heading
st.title("📄 AI Resume Analyzer")

st.markdown(
    "<p style='text-align:center; color:gray; font-size:18px;'>"
    "Smart AI-powered resume screening and skill gap analysis"
    "</p>",
    unsafe_allow_html=True
)

st.divider()

# Resume Upload
st.markdown("### 📤 Upload Your Resume")

uploaded_file = st.file_uploader(
    "Upload PDF Resume",
    type=["pdf"]
)

# Job Description
st.markdown("### 💼 Job Description")

job_description = st.text_area(
    "Paste the job description here",
    height=200,
    placeholder="Enter job requirements..."
)

# Analyze Button
if st.button("Analyze Resume", type="primary"):

    if uploaded_file is None:
        st.warning("Please upload your resume.")

    elif not job_description.strip():
        st.warning("Please enter a job description.")

    else:

        with st.spinner("Analyzing your resume..."):

            # Extract Resume Text
            resume_text = extract_resume_text(uploaded_file)

            if not resume_text.strip():

                st.error("Could not extract text from this PDF.")

            else:

                # Analyze Resume
                score, resume_skills, missing_skills = analyze_resume(
                    resume_text,
                    job_description
                )

                # Generate Suggestions
                suggestions = generate_suggestions(missing_skills)
                job_roles = recommend_job_roles(resume_skills)
                experience_level = detect_experience_level(resume_text)

                st.success("Resume Analysis Completed!")

                st.divider()

                # Dashboard Metrics
                col1, col2, col3 = st.columns(3)

                with col1:
                    st.metric(
                        "Resume Match Score",
                        f"{score}%"
                    )

                with col2:
                    st.metric(
                        "Skills Found",
                        len(resume_skills)
                    )

                with col3:
                    st.metric(
                        "Missing Skills",
                        len(missing_skills)
                    )

                # Progress Bar
                st.progress(score / 100)

                st.divider()

                # Skills Found
                st.subheader("✅ Skills Found in Resume")

                if resume_skills:
                    st.write(", ".join(resume_skills))
                else:
                    st.info("No known skills detected.")

                # Missing Skills
                st.subheader("❌ Missing Skills")

                if missing_skills:
                    for skill in missing_skills:
                        st.warning(skill)
                else:
                    st.success(
                        "All detected job skills are present!"
                    )

                st.divider()

                # Improvement Suggestions
                st.subheader("💡 Resume Improvement Suggestions")

                for suggestion in suggestions:
                    st.info(suggestion)

                st.divider()

                # Download PDF Report
                st.subheader("📥 Download Analysis Report")

                pdf_report = generate_pdf_report(
                    score,
                    resume_skills,
                    missing_skills,
                    suggestions
                )

                st.download_button(
                    label="Download PDF Report",
                    data=pdf_report,
                    file_name="Resume_Analysis_Report.pdf",
                    mime="application/pdf"
                )

                st.divider()
                st.subheader("🎯 Recommended Job Roles")

                for role in job_roles:
                    st.success(role)
                    st.divider()

                st.subheader("👨‍💼 Experience Level")

                st.info(f"Estimated Experience: {experience_level}")

                # Extracted Resume Text
                with st.expander("View Extracted Resume Text"):
                    st.write(resume_text)

# Footer
st.divider()

st.markdown("""
<div style="text-align:center; color:gray; padding:15px;">
    <p>📄 AI Resume Analyzer</p>
    <p>Built with Python, Streamlit and Machine Learning</p>
    <p>© 2026 AI Resume Analyzer</p>
</div>
""", unsafe_allow_html=True)
