import streamlit as st
from openai import OpenAI

# Configuration
st.set_page_config(page_title="NEC Computer License Tutor", layout="wide")
st.title("🎓 NEC Computer Engineering License AI Tutor")

# Sidebar for API Key and Syllabus Navigation
with st.sidebar:
    api_key = st.text_input("Enter OpenAI API Key", type="password")
    st.markdown("---")
    chapter = st.selectbox("Choose Chapter to Practice", [
        "1. Basic Electrical & Electronics",
        "2. Digital Logic & Microprocessor",
        "3. Programming (C/C++)",
        "4. Computer Organization",
        "5. Computer Networks",
        "6. Theory of Computation & Graphics",
        "7. DSA, Database & OS",
        "8. Software Engineering & OOAD",
        "9. AI and Neural Networks",
        "10. Project Management & Ethics"
    ])
    mode = st.radio("Mode", ["Quick Summary", "Generate 5 MCQs", "Ask a Doubt"])

if not api_key:
    st.warning("Please enter your OpenAI API key to start.")
else:
    client = OpenAI(api_key=api_key)

    system_prompt = f"""
    You are an expert tutor for the Nepal Engineering Council (NEC) License Exam for Computer Engineering.
    The syllabus covers: {chapter}.
    Your goal is to help the user pass the 100-mark MCQ exam.
    Focus on:
    1. Clarity of concepts.
    2. Generating MCQs with 4 options (A, B, C, D) and providing the correct answer with a brief explanation.
    3. Nepal-specific context for Chapter 10 (NEA, NEC Act).
    Keep answers concise and exam-oriented.
    """

    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Display chat history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Quick Action Buttons
    if st.button(f"Action: {mode}"):
        user_input = ""
        if mode == "Quick Summary":
            user_input = f"Give me a high-yield summary of key points for {chapter} that are likely to appear in MCQs."
        elif mode == "Generate 5 MCQs":
            user_input = f"Generate 5 challenging MCQs for {chapter} based on the syllabus. Include options and explain the answers at the end."
        
        if user_input:
            st.session_state.messages.append({"role": "user", "content": user_input})
            with st.chat_message("user"):
                st.markdown(user_input)

            with st.chat_message("assistant"):
                response = client.chat.completions.create(
                    model="gpt-4o",
                    messages=[{"role": "system", "content": system_prompt}] + st.session_state.messages
                )
                output = response.choices[0].message.content
                st.markdown(output)
                st.session_state.messages.append({"role": "assistant", "content": output})

    # Chat Input
    if prompt := st.chat_input("Ask a specific question from the syllabus..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            response = client.chat.completions.create(
                model="gpt-4o",
                messages=[{"role": "system", "content": system_prompt}] + st.session_state.messages
            )
            output = response.choices[0].message.content
            st.markdown(output)
            st.session_state.messages.append({"role": "assistant", "content": output})
