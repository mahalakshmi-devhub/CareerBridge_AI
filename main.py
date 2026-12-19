
import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="CareerBridge AI",
    page_icon="🚀",
    layout="wide"
)

# Main Heading
st.title("🚀 CareerBridge AI")

st.write(
    "Your Smart AI-Powered Career Assistant"
)

st.divider()

# Three Main Modules
st.header("Our AI Features")

tab1, tab2, tab3 = st.tabs([
    "Resume Analyzer",
    "AI Interview Simulator",
    "AccessAI Assistant"
])

with tab1:
    st.subheader("📄 Resume Analyzer")
    st.write("Upload your resume and analyze your skills.")
    resume = st.file_uploader(
        "Upload your Resume",
        type=["pdf", "docx", "txt"]
    )

    if resume:
        st.success("Resume uploaded successfully!")

with tab2:
    st.subheader("🎤 AI Interview Simulator")
    st.write("Practice interview questions and improve your skills.")

    answer = st.text_area("Enter your interview answer")

    if st.button("Submit Answer"):
        if answer:
            st.success("Your answer has been submitted!")
        else:
            st.warning("Please enter your answer.")

with tab3:
    st.subheader("♿ AccessAI Assistant")
    st.write("An accessibility assistant for users.")

    text = st.text_area("Enter text here")

    if st.button("Read Text"):
        if text:
            st.info("Text is ready for accessibility support.")
        else:
            st.warning("Please enter some text.")

st.divider()

st.write("© 2026 CareerBridge AI")
