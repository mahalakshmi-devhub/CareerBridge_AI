import streamlit as st
import streamlit.components.v1 as components
from PyPDF2 import PdfReader

st.title("🚀 CareerBridge AI")
st.write("AI-Powered Career Assistance Platform")

menu = st.radio("Choose Feature", ["Resume Analyzer", "AI Interview Simulator", "AccessAI Assistant"], horizontal=True)

if menu == "Resume Analyzer":
    st.header("📄 Resume Analyzer")
    file = st.file_uploader("Upload Resume", type=["pdf"])
    if file:
        text = ""
        for page in PdfReader(file).pages:
            text += page.extract_text() or ""
        text_low = text.lower()
        skills_list = ["python","java","c","html","css","javascript","sql","machine learning","ai","data analysis","communication","git","github"]
        found = [s for s in skills_list if s in text_low]
        missing = [s for s in skills_list if s not in text_low]
        score = int(len(found) / len(skills_list) * 100)
        st.success("Resume uploaded successfully!")
        st.metric("Resume Score", f"{score}%")
        st.write("**Skills Found:**", ", ".join(found) if found else "None")
        st.write("**Missing Skills:**", ", ".join(missing[:5]))
        st.write("**Suggestion:** Add projects, internship details and missing skills to improve your resume.")

elif menu == "AI Interview Simulator":
    st.header("🎤 AI Interview Simulator")
    questions = ["Tell me about yourself.", "What are your strengths?", "Why should we hire you?", "What skills do you have?"]
    if "q" not in st.session_state:
        st.session_state.q = 0
    q = st.session_state.q
    if "feedback" in st.session_state: st.success(st.session_state.feedback)
    if q < len(questions):
        st.write(f"**Question {q+1}:** {questions[q]}")
        ans = st.text_area("Type your answer")
        if st.button("Submit Answer"):
            if len(ans.split()) < 10:
                st.session_state.feedback =("Answer chala short undi. Konchem detail ga cheppandi.")
            else:
                st.session_state.feedback =("Good answer! Clear ga explain chesaru.")
            st.session_state.q += 1
            st.rerun()
    else:
        st.success("Interview completed! 🎉")
        if st.button("Restart Interview"):
            st.session_state.q = 0
            st.rerun()

else:
    st.header("♿ AccessAI Assistant")
    text = st.text_area("Enter text to read aloud")
    if st.button("Read Text") and text:
        safe = text.replace('"', '').replace("\n", " ")
        components.html(f"""
        <script>
        var msg = new SpeechSynthesisUtterance("{safe}");
        window.speechSynthesis.speak(msg);
        </script>
        """, height=0)
        st.info("Text is being read aloud...")

st.markdown("---")
st.caption("CareerBridge AI | Built for Hackathon")
