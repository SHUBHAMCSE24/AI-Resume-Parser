import streamlit as st
import pdfplumber
import re
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="AI Resume Parser",
    page_icon="📄",
    layout="wide"
)

skills_list = [
    "Python",
    "Java",
    "C++",
    "JavaScript",
    "HTML",
    "CSS",
    "Machine Learning",
    "Data Science",
    "SQL",
    "React",
    "Node.js",
    "AI",
    "Git",
    "Streamlit"
]

st.sidebar.title("📄 Resume Parser AI")
st.sidebar.write("Analyze resumes instantly using AI.")

st.title("📄 AI Resume Parser")
st.write("Upload a resume and extract important information.")

uploaded_file = st.file_uploader(
    "Upload Resume PDF",
    type=["pdf"]
)

if uploaded_file is not None:

    text = ""

    with pdfplumber.open(uploaded_file) as pdf:
        for page in pdf.pages:
            extracted = page.extract_text()

            if extracted:
                text += extracted

    # Name
    lines = text.split('\n')
    name = lines[0]

    # Email
    email = re.findall(
        r'[\w\.-]+@[\w\.-]+',
        text
    )

    # Phone
    phone = re.findall(
        r'\+?\d[\d -]{8,12}\d',
        text
    )

    # Skills
    found_skills = []

    for skill in skills_list:
        if skill.lower() in text.lower():
            found_skills.append(skill)

    # Resume Score
    score = len(found_skills) * 10

    if score > 100:
        score = 100

    # Layout
    col1, col2 = st.columns(2)

    with col1:

        st.subheader("👤 Name")
        st.success(name)

        st.subheader("📧 Email")
        if email:
            st.success(email[0])
        else:
            st.error("No Email Found")

        st.subheader("📱 Phone Number")
        if phone:
            st.success(phone[0])
        else:
            st.error("No Phone Number Found")

    with col2:

        st.subheader("🛠 Skills Detected")

        if found_skills:
            for skill in found_skills:
                st.write("✅", skill)
        else:
            st.error("No Skills Found")

        st.subheader("📊 Resume Score")

        st.progress(score)

        st.info(f"Resume Score: {score}/100")

    # AI Suggestions
    st.subheader("🤖 AI Suggestions")

    if score >= 80:
        st.success("Excellent Resume! Your resume looks strong.")
    elif score >= 50:
        st.warning("Good resume. Add more technical skills and projects.")
    else:
        st.error("Resume needs improvement. Add skills and experience.")

    # Pie Chart
    if found_skills:

        st.subheader("📈 Skills Distribution")

        skill_count = [1] * len(found_skills)

        fig, ax = plt.subplots()

        ax.pie(
            skill_count,
            labels=found_skills,
            autopct='%1.1f%%'
        )

        st.pyplot(fig)

    # Download Report
    data = {
        "Name": [name],
        "Email": [email[0] if email else "Not Found"],
        "Phone": [phone[0] if phone else "Not Found"],
        "Skills": [", ".join(found_skills)],
        "Resume Score": [score]
    }

    df = pd.DataFrame(data)

    csv = df.to_csv(index=False)

    st.download_button(
        label="📥 Download Resume Report",
        data=csv,
        file_name="resume_report.csv",
        mime="text/csv"
    )

    st.subheader("📌 Extracted Resume Text")

    st.text_area("", text, height=300)