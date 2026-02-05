import streamlit as st
import time
from gym_data import gym_faq

st.set_page_config(page_title="PowerFit Gym", layout="wide")

# ---------- Custom CSS ----------
st.markdown("""
<style>
.main {
    background-color: #0f172a;
}
.hero {
    text-align: center;
    padding: 30px;
    border-radius: 15px;
    background: linear-gradient(90deg, #1f2937, #111827);
    color: white;
    margin-bottom: 20px;
}
.card {
    padding: 20px;
    border-radius: 12px;
    background-color: #1f2937;
    color: white;
    margin-bottom: 15px;
    box-shadow: 0px 4px 10px rgba(0,0,0,0.3);
}
</style>
""", unsafe_allow_html=True)

# ---------- Hero Section ----------
st.markdown("""
<div class="hero">
<h1>🏋️ PowerFit Fitness Center</h1>
<p>Your Smart Gym Assistant • Train Hard • Stay Strong</p>
</div>
""", unsafe_allow_html=True)

# ---------- Sidebar ----------
st.sidebar.title("📌 Gym Info")
st.sidebar.write("🕒 Open: 5 AM – 11 PM")
st.sidebar.write("💰 Monthly: ₹2500")
st.sidebar.write("🏋️ Personal Trainers")
st.sidebar.write("📍 City Center")
st.sidebar.write("📞 Contact: Front Desk")

# ---------- Layout ----------
col1, col2 = st.columns([2, 2])

# ---------- Chatbot Logic ----------
def get_answer(user_question):
    user_question = user_question.lower()
    for keyword in gym_faq:
        if keyword in user_question:
            return gym_faq[keyword]
    return "Sorry, I couldn’t find that info. Try asking about timings, fees, or facilities."

# ---------- Chat Section ----------
with col1:
    st.subheader("💬 Chat with Gym Assistant")

    if "chat" not in st.session_state:
        st.session_state.chat = []

    for role, msg in st.session_state.chat:
        with st.chat_message(role):
            st.write(msg)

    question = st.chat_input("Ask your question...")

    if question:
        # Show user message
        st.session_state.chat.append(("user", question))
        with st.chat_message("user"):
            st.write(question)

        # Assistant typing animation
        with st.chat_message("assistant"):
            typing_placeholder = st.empty()

            for dots in ["Typing.", "Typing..", "Typing..."] * 2:
                typing_placeholder.write(dots)
                time.sleep(0.4)

            answer = get_answer(question)
            typing_placeholder.write(answer)

        st.session_state.chat.append(("assistant", answer))

# ---------- Info Cards ----------
with col2:
    st.subheader("🔥 Facilities")

    st.markdown('<div class="card">🏃 Cardio Zone</div>', unsafe_allow_html=True)
    st.markdown('<div class="card">🏋️ Weight Training</div>', unsafe_allow_html=True)
    st.markdown('<div class="card">🧘 Yoga Studio</div>', unsafe_allow_html=True)
    st.markdown('<div class="card">🚿 Locker & Showers</div>', unsafe_allow_html=True)
    st.markdown('<div class="card">👨‍🏫 Personal Training</div>', unsafe_allow_html=True)
