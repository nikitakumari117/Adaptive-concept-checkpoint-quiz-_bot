import streamlit as st


def show_stats():

    progress = (
        st.session_state.question_no /
        st.session_state.total_questions
    )

    # ---------------- Progress ---------------- #

    st.markdown("## 📊 Progress")

    st.progress(progress)

    st.write(
        f"Questions Attempted: "
        f"{st.session_state.question_no}/"
        f"{st.session_state.total_questions}"
    )

    st.divider()

    # ---------------- Live Stats ---------------- #

    st.markdown("## ⭐ Live Stats")

    score = st.session_state.get("score", 0)
    accuracy = st.session_state.get("accuracy", 0)
    difficulty = st.session_state.get("difficulty", "Easy")
    streak = st.session_state.get("streak", 0)

    st.metric(
        label="🏆 Score",
        value=f"{score}/{st.session_state.question_no}"
    )

    st.metric(
        label="🎯 Accuracy",
        value=f"{accuracy}%"
    )

    st.metric(
        label="📈 Difficulty",
        value=difficulty
    )

    st.metric(
        label="🔥 Streak",
        value=streak
    )

    st.divider()

    # ---------------- Did You Know ---------------- #

    st.success("""
### 🧠 Did You Know?

Python lists can store different data types together.

Example:

```python
data = [10, "Hello", 3.14, True]
               """)