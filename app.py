import json
from datetime import datetime
import streamlit as st
from orchestrator.graph import build_graph

HISTORY_FILE = "data/learning_history.json"


# ---------- SAFE JSON HELPER ----------
def safe_load_json(path):
    try:
        with open(path, "r") as f:
            content = f.read().strip()
            return json.loads(content) if content else []
    except (FileNotFoundError, json.JSONDecodeError):
        return []


# ---------- SESSION INIT ----------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = None


# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="Enterprise Adaptive Learning System",
    layout="wide"
)


# ---------- LOGIN PAGE ----------
if not st.session_state.logged_in:
    st.title("🔐 Enterprise Adaptive Learning System")

    st.subheader("Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username and password:
            st.session_state.logged_in = True
            st.session_state.username = username
            st.success("Login successful")
            st.rerun()
        else:
            st.error("Please enter username and password")

    st.stop()


# ---------- MAIN APPLICATION ----------
st.title("🎓 Enterprise Adaptive Learning System")
st.caption(f"Logged in as: **{st.session_state.username}**")

with st.sidebar:
    st.subheader("Configuration")
    api_key = st.text_input("Google AI Studio API Key", type="password")

goal = st.text_input(
    "Enter your learning goal",
    placeholder="Learn Python basics in 5 days"
)

feedback = st.text_area(
    "Optional feedback",
    placeholder="Was this plan useful? What can be improved?"
)

explain_mode = st.checkbox("Explain system decisions")

if st.button("Generate Learning Plan"):
    if not api_key or not goal:
        st.error("Please provide API key and learning goal")
    else:
        with st.spinner("🤖 Multi-agents collaborating..."):
            graph = build_graph(api_key)
            result = graph.invoke({
                "goal": goal,
                "feedback": feedback
            })

            curriculum = result.get("curriculum", "No curriculum generated")
            persona = result.get("persona", "Unknown")

            st.success("Learning Plan Generated")

            st.info(f"🧠 Detected Learner Level: **{persona}**")

            if explain_mode:
                st.warning(
                    f"The system classified you as **{persona}** based on keywords "
                    f"and intent detected in your learning goal."
                )

            # ---------- SAVE HISTORY ----------
            record = {
                "timestamp": datetime.now().isoformat(),
                "user": st.session_state.username,
                "goal": goal,
                "persona": persona,
                "curriculum": curriculum
            }

            data = safe_load_json(HISTORY_FILE)
            data.append(record)

            with open(HISTORY_FILE, "w") as f:
                json.dump(data, f, indent=2)

            # ---------- UI TABS ----------
            tab1, tab2 = st.tabs(["📘 Curriculum", "📤 Export"])

            with tab1:
                st.write(curriculum)

            with tab2:
                st.download_button(
                    label="⬇️ Download Learning Plan",
                    data=curriculum,
                    file_name="learning_plan.txt",
                    mime="text/plain"
                )


# ---------- HISTORY ----------
st.divider()
st.subheader("📚 Recent Learning History")

history = safe_load_json(HISTORY_FILE)

user_history = [
    h for h in history if h.get("user") == st.session_state.username
]

if user_history:
    for h in reversed(user_history[-5:]):
        st.markdown(f"**Goal:** {h['goal']}")
        st.caption(f"{h['timestamp']} | Level: {h.get('persona')}")
else:
    st.info("No history yet for this user")
