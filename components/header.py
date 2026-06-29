import streamlit as st


def show_header():

    st.markdown("""
    <style>

    .header{

        background:linear-gradient(90deg,#5B4BFF,#7C5CFF);

        padding:28px;

        border-radius:18px;

        color:white;

        box-shadow:0px 10px 30px rgba(0,0,0,.15);

        margin-bottom:25px;
    }

    .header-row{

        display:flex;

        justify-content:space-between;

        align-items:center;
    }

    .title{

        font-size:38px;

        font-weight:700;

        margin-bottom:8px;
    }

    .subtitle{

        font-size:18px;

        opacity:.9;
    }

    .right-box{

        text-align:right;
    }

    .right-title{

        font-size:24px;

        font-weight:700;
    }

    .right-sub{

        font-size:16px;

        opacity:.9;
    }

    </style>

    <div class="header">

        <div class="header-row">

            <div>

                <div class="title">
                    🤖 Adaptive Concept Checkpoint Quiz Bot
                </div>

                <div class="subtitle">
                    Personalized Learning • AI Powered • Real-Time Analytics
                </div>

            </div>

            <div class="right-box">

                <div class="right-title">
                    🏆 Keep Learning!
                </div>

                <div class="right-sub">
                    Every Question Makes You Better 🚀
                </div>

            </div>

        </div>

    </div>

    """, unsafe_allow_html=True)