import streamlit as st
from PIL import Image
from pathlib import Path


def show_sidebar():

    # ---------------- Welcome ---------------- #

    st.markdown("## 👋 Welcome!")

    st.write("Let's test your knowledge and adapt as you go.")

    st.divider()

    # ---------------- Name ---------------- #

    st.markdown("### 👤 Your Details")

    st.text_input(
        "Enter your name",
        placeholder="Your Name...",
        key="name"
    )

    st.divider()

    # ---------------- Subject ---------------- #

    st.markdown("### 📚 Select Subject")

    st.selectbox(
        "",
        [
            "Python",
            "Java",
            "C++",
            "DBMS",
            "Operating System",
            "Computer Networks"
        ],
        key="subject"
    )

    st.divider()

    # ---------------- Difficulty ---------------- #

    st.markdown("### 🎯 Select Difficulty")

    st.radio(
        "",
        [
            "Easy",
            "Medium",
            "Hard"
        ],
        key="difficulty"
    )

    st.write("")

    # ---------------- Start Button ---------------- #

    if st.button(
        "▶ Start Quiz",
        key="start_quiz",
        use_container_width=True,
        type="primary"
    ):
        st.session_state.quiz_started = True
        st.success("Quiz Started!")

    st.write("")
    st.write("")

    # ---------------- Info ---------------- #

    st.info(
        "🤖 This quiz automatically adapts its difficulty based on your performance."
    )

    st.write("")

    # ---------------- Robot Image ---------------- #

    image_path = Path("assets/robot.png")

    if image_path.exists():

        image = Image.open(image_path)

        st.image(
            image,
            use_container_width=True
        )

    else:

        st.warning("robot.png not found inside assets folder.")