import streamlit as st


def check_answer(question, selected):

    if selected == question["answer"]:

        st.session_state.score += 1
        st.session_state.streak += 1

        if st.session_state.difficulty == "Easy":
            st.session_state.difficulty = "Medium"

        elif st.session_state.difficulty == "Medium":
            st.session_state.difficulty = "Hard"

    else:

        st.session_state.streak = 0

        if st.session_state.difficulty == "Hard":
            st.session_state.difficulty = "Medium"

        elif st.session_state.difficulty == "Medium":
            st.session_state.difficulty = "Easy"


def update_accuracy():

    attempted = st.session_state.current_question + 1

    st.session_state.accuracy = round(
        (st.session_state.score / attempted) * 100
    )