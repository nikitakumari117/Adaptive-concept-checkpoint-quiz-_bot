import streamlit as st
from utils.adaptive import check_answer, update_accuracy


def show_question_card(question):

    progress = (
        (st.session_state.current_question + 1)
        / st.session_state.total_questions
    )

    # ---------- Card Start ----------
    st.markdown("""
    <div style="
        background:white;
        padding:25px;
        border-radius:18px;
        box-shadow:0 8px 25px rgba(0,0,0,.08);
        margin-bottom:20px;
    ">
    """, unsafe_allow_html=True)

    # ---------- Progress ----------
    c1, c2 = st.columns([5, 1])

    with c1:
        st.markdown(
            f"### Question {st.session_state.current_question+1}/{st.session_state.total_questions}"
        )

    with c2:
        st.markdown(
            f"### {int(progress*100)}%"
        )

    st.progress(progress)

    st.write("")

    # ---------- Question ----------
    st.markdown(
        f"""
        <h3 style='color:#222;font-weight:600;'>
        {question["question"]}
        </h3>
        """,
        unsafe_allow_html=True
    )

    st.write("")

    answer = st.radio(
        "",
        question["options"],
        key=f"q_{st.session_state.current_question}"
    )

    st.write("")

    st.info(f"💡 Hint: {question['hint']}")

    st.write("")

    # ---------- Buttons ----------
    prev, next = st.columns(2)

    with prev:

        if st.button(
            "⬅ Previous",
            key=f"prev_{st.session_state.current_question}",
            use_container_width=True
        ):

            if st.session_state.current_question > 0:

                st.session_state.current_question -= 1

                st.rerun()

    with next:

        if st.button(
            "Next ➜",
            key=f"next_{st.session_state.current_question}",
            use_container_width=True
        ):

            check_answer(question, answer)

            update_accuracy()

            if st.session_state.current_question < st.session_state.total_questions - 1:

                st.session_state.current_question += 1

            else:

                st.success("🎉 Quiz Completed!")

            st.rerun()

    st.write("")

    st.success("""
### 📈 Adaptive Learning

✅ Correct Answer → Difficulty increases

❌ Wrong Answer → Difficulty decreases
""")

    st.markdown("</div>", unsafe_allow_html=True)