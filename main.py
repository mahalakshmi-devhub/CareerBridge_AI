import streamlit as st
import streamlit.components.v1 as components
from PyPDF2 import PdfReader

st.title("🚀 CareerBridge AI")
st.write("AI-Powered Career Assistance Platform")

menu = st.radio("Choose Feature", ["Resume Analyzer", "AI Interview Simulator", "VoiceAI Assistant"], horizontal=True)

if menu == "Resume Analyzer":
    st.header("📄 Resume Analyzer")
    file = st.file_uploader("Upload Resume", type=["pdf"])
    if file:
        text = ""
        for page in PdfReader(file).pages:
            text += page.extract_text() or ""
        skills_list = ["python", "java", "c", "html", "css", "javascript", "sql", "machine learning", "ai", "data analysis", "communication", "excel", "react"]
        found = [s for s in skills_list if s in text.lower()]
        missing = [s for s in skills_list if s not in text.lower()]
        score = int(len(found) / len(skills_list) * 100)
        st.success(f"Resume Score: {score}/100")
        st.write("**Found Skills:**", ", ".join(found) if found else "None")
        st.write("**Missing Skills:**", ", ".join(missing[:5]))
        if score >= 60:
            st.info("Good resume. Projects and experience add chesthe inka better avuthundi.")
        elif score >= 30:
            st.info("Average resume. Inka skills and projects add cheyandi.")
        else:
            st.info("Resume weak ga undi. Skills, projects, education clear ga rayandi.")

elif menu == "AI Interview Simulator":
    st.header("🎯 AI Interview Simulator")
    questions = [
        ("Tell me about yourself", ["name", "from", "interested", "learner", "career", "skills"], "Peru, place, interest, skills cheppali."),
        ("What are your strengths?", ["hardworking", "punctual", "team", "positive", "adapt", "honest"], "Hardworking, team work, positive attitude cheppali."),
        ("Why do you want this job?", ["learn", "grow", "career", "company", "skills", "opportunity"], "Learn cheyali, grow avvali ani reason cheppali."),
        ("What skills do you have?", ["communication", "computer", "python", "problem", "typing", "excel"], "Technical and communication skills cheppali."),
        ("Where do you see yourself in 5 years?", ["years", "position", "grow", "learn", "successful", "company"], "5 years lo mee goal clear ga cheppali."),
    ]
    funny_words = ["samosa", "wifi", "battery", "joke", "funny", "lol", "haha", "phone", "fighting", "sleep", "food", "biryani", "movie", "cricket", "exam bell"]
    if "q_index" not in st.session_state:
        st.session_state.q_index = 0
    if "feedback" not in st.session_state:
        st.session_state.feedback = ""
    i = st.session_state.q_index
    if i >= len(questions):
        st.success("🎉 Interview Complete! Baga practice chesaru.")
        if st.button("Restart Interview"):
            st.session_state.q_index = 0
            st.session_state.feedback = ""
            st.rerun()
    else:
        question, keywords, tip = questions[i]
        st.subheader(f"Question {i + 1}: {question}")
        answer = st.text_area("Your Answer", key=f"answer_{i}")
        if st.button("Submit Answer"):
            if not answer.strip():
                st.warning("Mundhu answer type cheyandi.")
            else:
                matched = [k for k in keywords if k in answer.lower()]
                funny_found = [w for w in funny_words if w in answer.lower()]
                score = min(10, len(matched) * 2 + (2 if len(answer.split()) >= 15 else 0))
                if funny_found:
                    score = min(score, 4)
                    msg = "Answer funny ga undi 😂 Interview lo professional ga cheppali."
                    tip = "Funny words vadakunda, serious ga answer cheppandi."
                elif score >= 8:
                    msg = "Excellent answer! Correct points anni cover chesaru."
                elif score >= 5:
                    msg = "Good answer, kani inka konni important points add cheyali."
                elif score >= 3:
                    msg = "Average answer. Inka clear ga, peddaga cheppali."
                else:
                    msg = "Weak answer. Question ki sambandhinchina points levu."
                st.session_state.feedback = f"**Score: {score}/10**\n\n{msg}\n\n**Correct ga cheppina points:** {', '.join(matched) if matched else 'None'}\n\n**Funny words:** {', '.join(funny_found) if funny_found else 'None'}\n\n**Tip:** {tip}"
                st.session_state.q_index += 1
                st.rerun()
        if st.session_state.feedback:
            st.success(st.session_state.feedback)

elif menu == "VoiceAI Assistant":
    st.header("🔊 VoiceAI Assistant")
    st.write("Type your text and listen to it in voice.")
    text = st.text_area("Enter text to speak")
    size = st.slider("Text Size", 16, 40, 24)
    if text:
        st.markdown(f"<p style='font-size:{size}px'>{text}</p>", unsafe_allow_html=True)
        if st.button("🔊 Speak"):
            safe = text.replace('"', "").replace("\n", " ")
            components.html(f'<script>speechSynthesis.speak(new SpeechSynthesisUtterance("{safe}"));</script>', height=0)
st.divider()
st.header("📄 Job Match Score")
st.write("Paste your resume text and job description to check your match.")

resume_text = st.text_area("Paste Resume Text", height=150)
job_text = st.text_area("Paste Job Description", height=150)

skills = ["python", "java", "sql", "html", "css", "javascript", "react", "machine learning", "data analysis", "excel", "communication", "aws", "docker", "git", "streamlit"]

if st.button("Check Match Score"):
    resume_lower = resume_text.lower()
    job_lower = job_text.lower()
    required = [s for s in skills if s in job_lower]
    matched = [s for s in required if s in resume_lower]
    missing = [s for s in required if s not in resume_lower]

    if required:
        score = int(len(matched) / len(required) * 100)
        st.metric("Job Match Score", f"{score}%")
        st.progress(score / 100)
        st.success("Matched Skills: " + (", ".join(matched) if matched else "None"))
        st.warning("Missing Skills: " + (", ".join(missing) if missing else "None"))

        if missing:
            st.subheader("🗺️ Your Skill Roadmap")
            for i, skill in enumerate(missing, 1):
                st.write(f"Week {i}: Learn {skill.title()}")
    else:
        st.info("Job description lo skills kanipinchaledu. Inkonchem pedda description paste chey.")
