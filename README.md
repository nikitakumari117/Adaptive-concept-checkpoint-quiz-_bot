# 🔹 Quiz Bot: Adaptive AI-Powered Learning Platform

An intelligent, adaptive quiz application built with **Streamlit**, powered by **Groq Cloud (Llama 3.1 LLM)** for real-time evaluations and **Tavily Search API** for automated web context fetching. The application monitors user performance dynamically and provides rich analytics using **Matplotlib** alongside interactive chatbot feedback.

---

## 🚀 Live Deployment

The project is hosted live on **Streamlit Community Cloud**.

- **Deployment Workflow:** Connected directly via GitHub Repository integration.
- **Environment Configuration:** Automatically managed via `requirements.txt`.
- **Secrets Management:** Sensitive API credentials (`GROQ_API_KEY` & `TAVILY_API_KEY`) are encrypted securely using Streamlit's native Secrets Infrastructure (`st.secrets`) instead of being exposed in the public code.

---

## 🛠️ Key Architectural Components

### 1. `app.py` (The Core Engine)

Acts as the central controller of the application layout, user interface, session memory, and state coordination.

- **Session State Management:** Leverages `st.session_state` to retain user data (current active page, score, current question state, performance counts) securely across script reruns without losing progress.
- **Navigation Control:** Controls multi-page navigation seamlessly ("🏠 Dashboard", "📝 Live Quiz", "📊 Performance", "🏆 Leaderboard") based on sidebar user selections.

### 2. User Data Management (`user_data.json`)

Implements a lightweight, local file-based database architecture.

- **`load_users()`**: Parses the structural JSON file into Python dictionaries upon execution, utilizing full exception-handling fallback safeguards.
- **`save_users()`**: Writes back user historical metrics (total questions answered, scores, timestamps, and rank tracking) with structural indentation for persistent profile updates.

### 3. Real-Time Web Context Fetching (`Tavily API`)

- Combats LLM hallucinations by dynamically searching the web for specific Python topics.
- Employs robust fallback structures (`try-except`) to serve hardcoded baseline documentation if a network timeout or API limit occurs.

### 4. Adaptive LLM Evaluation (`Groq Client`)

- Utilizes `llama-3.1-8b-instant` for sub-second text and explanation generation.
- Employs structured system prompting to bind the model response to clear string syntax profiles (`Question:`, `A)`, `B)`, `C)`, `D)`, `Answer:`).
- Parses raw text output cleanly back into front-end radio buttons using dynamic string slicing routines (`parse_mcq()`).

### 5. Data Analytics Dashboard (`Matplotlib`)

- Plots responsive performance graphs (such as metric scorecards and error-distribution charts) at the end of each session to visualize historical progress data cleanly.

---

## 🎨 Gamified Rank Progression

Users scale through structural ranking thresholds depending on their historical score profiles accumulated in the local ledger:

- **Score >= 150** ➔ 🥇 Blue Diamond Master
- **Score >= 90** ➔ 🥈 Sapphire Veteran
- **Score >= 40** ➔ 🥉 Cobalt Elite
- **Score < 40** ➔ 🔰 Cyan Novice

---

## 📦 Local Installation & Setup

1. **Clone the repository:**

   ```bash
   git clone [https://github.com/nikitakumari117/Adaptive-concept-checkpoint-quiz-_bot.git]
   cd quiz-bot
   ```

2. Install dependencies:
   Bash
   pip install -r requirements.txt

3. Configure local environment variables:
   Create a .env file in the root directory of your project and insert your API credentials:

   Code snippet
   GROQ_API_KEY=your_actual_groq_api_key_here
   TAVILY_API_KEY=your_actual_tavily_api_key_here

4. Launch the application:

   Bash
   streamlit run app.py
