import streamlit as st
import json, os
import matplotlib.pyplot as plt
from groq import Groq
from tavily import TavilyClient
from dotenv import load_dotenv

load_dotenv()
# ---------------- CONFIG ---------------- #
GROQ_API_KEY = st.secrets["GROQ_API_KEY"]
TAVILY_API_KEY = st.secrets["TAVILY_API_KEY"]

groq_client = Groq(api_key=GROQ_API_KEY)
tavily = TavilyClient(api_key=TAVILY_API_KEY)

st.set_page_config(page_title="Adaptive Concept Checkpoint Quiz Bot ", layout="wide", page_icon="🔹")

# ---------------- SESSION STATE ---------------- #
if "page" not in st.session_state: st.session_state.page = "🏠 Dashboard"
if "mcq" not in st.session_state: st.session_state.mcq = None
if "score" not in st.session_state: st.session_state.score = 0
if "level" not in st.session_state: st.session_state.level = "easy"
if "correct" not in st.session_state: st.session_state.correct = 0
if "wrong" not in st.session_state: st.session_state.wrong = 0
if "total" not in st.session_state: st.session_state.total = 0
if "recent_topics" not in st.session_state: st.session_state.recent_topics = []

# ---------------- USER DATA ---------------- #
USER_FILE = "user_data.json"

def load_users():
    if not os.path.exists(USER_FILE): return {}
    try: return json.load(open(USER_FILE))
    except: return {}

def save_users(users):
    json.dump(users, open(USER_FILE, "w"), indent=4)

users = load_users()

# ---------------- SIDEBAR NAVIGATION ---------------- #
with st.sidebar:
    st.title("🔹 Quiz Bot ")
    username = st.text_input("👤  Name", placeholder="Type your name...")
    
    if not username:
        st.info("🔵 Please enter your name to unlock the system dashboard.")
        st.stop()
        
    if username not in users:
        users[username] = {"score": 0, "correct": 0, "wrong": 0, "total": 0, "recent_topics": []}
        save_users(users)

    # Sync state
    st.session_state.score = users[username].get("score", 0)
    st.session_state.correct = users[username].get("correct", 0)
    st.session_state.wrong = users[username].get("wrong", 0)
    st.session_state.total = users[username].get("total", 0)
    st.session_state.recent_topics = users[username].get("recent_topics", [])

    def get_medal(score):
        if score >= 150: return "🥇 Blue Diamond Master"
        elif score >= 90: return "🥈 Sapphire Veteran"
        elif score >= 40: return "🥉 Cobalt Elite"
        return "🔰 Cyan Novice"

    st.divider()
    st.metric("🎯 Total Score", st.session_state.score)
    st.info(f"🏆 Rank: **{get_medal(st.session_state.score)}**")
    st.divider()
    
    menu = st.radio("Navigation Menu", ["🏠 Dashboard", "📝 Live Quiz", "📊 Performance", "🏆 Leaderboard"])
    st.session_state.page = menu

# ---------------- CORE AI FUNCTIONS ---------------- #
def get_content(topic):
    try:
        result = tavily.search(query=topic)
        return result["results"][0]["content"]
    except:
        return "Python is a modern object-oriented programming language designed for AI and web architectures."

def generate_mcq(text, level):
    try:
        response = groq_client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": f"Create 1 multiple choice question ({level} difficulty) based on the text. Format exactly like this:\nQuestion: [The Question]\nA) [Option 1]\nB) [Option 2]\nC) [Option 3]\nD) [Option 4]\nAnswer: [Only the correct option letter, e.g., A]"},
                {"role": "user", "content": text}
            ]
        )
        return response.choices[0].message.content
    except:
        return None

def parse_mcq(text):
    if not text: return None, [], ""
    q, options, ans = "", [], ""
    for line in text.split("\n"):
        line = line.strip()
        if line.startswith("Question:"):
            q = line.replace("Question:", "").strip()
        elif line.startswith(("A)", "B)", "C)", "D)", "A.", "B.", "C.", "D.")):
            options.append(line)
        elif line.startswith("Answer:"):
            ans = line.replace("Answer:", "").strip()
    return q, options, ans

# ---------------- NAVIGATION ROUTING ---------------- #

# 🏠 ADVANCED DASHBOARD
if st.session_state.page == "🏠 Dashboard":
    st.title(f"🔵 Control Center: {username}")
    st.caption("Real-time telemetry, progression metrics, and automated cognitive evaluations.")
    
    # ROW 1: Premium Metrics Grid
    with st.container(border=True):
        st.write("📈 **Core Performance Indicators**")
        col1, col2, col3, col4 = st.columns(4)
        
        accuracy = (st.session_state.correct / st.session_state.total * 100) if st.session_state.total > 0 else 0
        
        col1.metric("🔥 Total Experience (XP)", f"{st.session_state.score} XP")
        col2.metric("🎯 Precision Accuracy", f"{accuracy:.1f}%")
        col3.metric("✅ Solved Matrix", f"{st.session_state.correct}/{st.session_state.total}")
        
        streak_val = max(1, st.session_state.correct // 3) if st.session_state.total > 0 else 0
        col4.metric("⚡ Daily Quiz Streak", f"{streak_val} Days", delta="Active")

    # ROW 2: Gamification Progress Bar
    with st.container(border=True):
        st.write("🛡️ **Next Rank Progression**")
        next_milestone = 150 if st.session_state.score < 150 else (300 if st.session_state.score < 300 else st.session_state.score + 100)
        progress_pct = min(1.0, float(st.session_state.score / next_milestone))
        st.progress(progress_pct, text=f"Progress to next major rank tier ({st.session_state.score} / {next_milestone} XP)")

    # ROW 3: Split Layout for Logs & AI Insights
    split_col1, split_col2 = st.columns([1, 1])
    
    with split_col1:
        with st.container(border=True):
            st.write("📋 **Recent Evaluated Topics**")
            if st.session_state.recent_topics:
                for idx, t in enumerate(reversed(st.session_state.recent_topics[-4:]), 1):
                    st.write(f"`⚡ {idx}.` {t.title()}")
            else:
                st.caption("No search history indexed yet. Launch a session to populate.")
                
    with split_col2:
        with st.container(border=True):
            st.write("🤖 **AI Diagnostic Recommendation**")
            if st.session_state.total == 0:
                st.info("💡 System Ready: Input a high-level concept topic in the 'Live Quiz' panel to start benchmarking.")
            elif accuracy < 50:
                st.warning("⚠️ Critical: Precision drops below 50%. Switch Engine mode to 'Adaptive System' for better skill leveling.")
            else:
                st.success("🚀 Optimal: Accuracy metrics are exceptional. Push your limits with 'Manual Selection' -> Hard Difficulty!")

    st.write("")
    if st.button("🚀 Initialize Next Evaluation Cycle", type="primary", use_container_width=True):
        st.session_state.page = "📝 Live Quiz"
        st.rerun()

# 📝 LIVE QUIZ
elif st.session_state.page == "📝 Live Quiz":
    st.title("📝 AI Live Quiz Bot")
    
    with st.container(border=True):
        t_col1, t_col2, t_col3 = st.columns([2, 1, 1])
        topic = t_col1.text_input("🎯 Target Topic", placeholder="e.g. Quantum Mechanics, Kubernetes, Finance")
        mode = t_col2.selectbox("Engine Core Mode", ["Adaptive System", "Fixed Difficulty"])
        
        if mode == "Fixed Difficulty":
            level = t_col3.selectbox("Difficulty", ["easy", "medium", "hard"])
        else:
            level = st.session_state.level
            t_col3.info(f"⚡ Current Level: {level.upper()}")

    if st.button("✨ Compile AI Question", type="primary", use_container_width=True):
        if not topic:
            st.error("⚠️ Enter a topic to trigger the AI parser.")
        else:
            with st.status("🤖 Syncing data modules & compiling question...", expanded=True) as status:
                content = get_content(topic)
                mcq_raw = generate_mcq(content, level)
                st.session_state.mcq = parse_mcq(mcq_raw)
                
                if topic not in st.session_state.recent_topics:
                    st.session_state.recent_topics.append(topic)
                    
                status.update(label="Question Loaded Successfully!", state="complete")

    # AI ATTRACTIVE QUESTION BOX DESIGN
    if st.session_state.mcq and st.session_state.mcq[0]:
        q, options, ans = st.session_state.mcq
        
        st.write("")
        with st.chat_message("assistant", avatar="🤖"):
            st.markdown(f"### ❓ {q}")
            st.caption(f"Difficulty Mode: {level.upper()} | Sub-system Engine")
            
        with st.container(border=True):
            user_ans = st.radio("⚡ **Select the absolute correct option framework:**", options, index=None)

        col_btn1, col_btn2 = st.columns(2)
        
        if col_btn1.button("🔷 Verify Solution", type="primary", use_container_width=True):
            if not user_ans:
                st.warning("Please pick an option to evaluate.")
            else:
                st.session_state.total += 1
                is_correct = user_ans.strip().startswith(ans) or ans in user_ans

                if is_correct:
                    st.success("🎉 Correct Answer! +10 Score Added.")
                    st.session_state.score += 10
                    st.session_state.correct += 1
                    if mode == "Adaptive System":
                        if st.session_state.level == "easy": st.session_state.level = "medium"
                        elif st.session_state.level == "medium": st.session_state.level = "hard"
                else:
                    st.error(f"❌ Incorrect. Correct response framework was option: {ans}")
                    st.session_state.wrong += 1
                    if mode == "Adaptive System":
                        if st.session_state.level == "hard": st.session_state.level = "medium"
                        elif st.session_state.level == "medium": st.session_state.level = "easy"
                
                users[username] = {
                    "score": st.session_state.score, "correct": st.session_state.correct,
                    "wrong": st.session_state.wrong, "total": st.session_state.total,
                    "recent_topics": st.session_state.recent_topics
                }
                save_users(users)

        if col_btn2.button("➡️ Fetch Next Sequence", type="primary", use_container_width=True):
            if not topic: st.error("Topic missing.")
            else:
                content = get_content(topic)
                mcq_raw = generate_mcq(content, st.session_state.level)
                st.session_state.mcq = parse_mcq(mcq_raw)
                st.rerun()

# 📊 PERFORMANCE
elif st.session_state.page == "📊 Performance":
    st.title("📊 Performance Engine Telemetry")

    total = st.session_state.total
    correct = st.session_state.correct
    wrong = st.session_state.wrong

    if total == 0:
        st.info("🔵 Telemetry empty. Complete at least one assessment quiz block.")
    else:
        accuracy = (correct / total) * 100
        
        with st.container(border=True):
            col1, col2, col3 = st.columns(3)
            col1.metric("🎯 True Accuracy", f"{accuracy:.1f}%")
            col2.metric("✅ Confirmed Correct", correct)
            col3.metric("❌ Fault Errors", wrong)

        st.divider()
        g_col1, g_col2 = st.columns(2)
        with g_col1:
            st.subheader("📈 Performance Timeline")
            st.line_chart({"Correct Blocks": [0, correct], "Total Plays": [0, total]})
            
        with g_col2:
            st.subheader("📊 Blue Ratio Metrics")
            fig, ax = plt.subplots(figsize=(4, 4))
            ax.pie(
                [correct, wrong],
                labels=["Correct", "Wrong"],
                autopct='%1.1f%%',
                colors=["#1f77b4", "#aec7e8"],
                textprops={'color':"white"}
            )
            fig.patch.set_facecolor('none')
            ax.set_facecolor('none')
            st.pyplot(fig)

# 🏆 LEADERBOARD
elif st.session_state.page == "🏆 Leaderboard":
    st.title("🏆 Leaderboard Standings")
    
    if users:
        sorted_users = sorted(users.items(), key=lambda x: x[1].get("score", 0), reverse=True)
        
        leaderboard_list = []
        for index, (player, data) in enumerate(sorted_users, 1):
            rank_icon = "🔵 Top 1" if index == 1 else "🔹 Top 2" if index == 2 else "🔹 Top 3" if index == 3 else f"Rank {index}"
            leaderboard_list.append({
                "Matrix Rank": rank_icon,
                "User Signature": player,
                "Accumulated Score": data.get("score", 0),
                "Total Evaluation Cycles": data.get("total", 0)
            })
            
        st.dataframe(leaderboard_list, use_container_width=True, hide_index=True)
    else:
        st.info("Database structure currently empty.")

# ---------------- SAFE EXIT INTEGRITY SAVE ---------------- #
if username:
    users[username] = {
        "score": st.session_state.score,
        "correct": st.session_state.correct,
        "wrong": st.session_state.wrong,
        "total": st.session_state.total,
        "recent_topics": st.session_state.recent_topics
    }
    save_users(users)