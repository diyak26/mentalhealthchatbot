import streamlit as st
import model
import datetime
import matplotlib.pyplot as plt

st.set_page_config(page_title="AI Mental Health Chatbot", page_icon="💚", layout="centered")

# --- Green-Themed UI with Gradient Background ---
st.markdown("""
    <style>
    /* Gradient background */
    body {
        background: linear-gradient(135deg, #e8f5e9, #c8e6c9, #a5d6a7);
        background-attachment: fixed;
        color: #1b5e20;
    }

    /* Chat bubbles */
    .user-msg {
        background-color: #a5d6a7;
        padding: 12px;
        border-radius: 20px 20px 5px 20px;
        margin: 8px 0;
        text-align: right;
        font-size: 18px;
        font-weight: 500;
        color: #1b5e20;
        animation: fadeIn 0.8s ease-in-out;
    }
    .bot-msg {
        background-color: #c8e6c9;
        padding: 12px;
        border-radius: 20px 20px 20px 5px;
        margin: 8px 0;
        text-align: left;
        font-size: 18px;
        font-weight: 500;
        color: #1b5e20;
        animation: fadeIn 0.8s ease-in-out;
    }

    /* Animations */
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }

    /* Title + Subtitle */
    .title { color: #1b5e20; text-align: center; font-size: 34px; font-weight: bold; margin-bottom: 0; }
    .subtitle { color: #388e3c; text-align: center; font-size: 18px; margin-top: 0; font-style: italic; }

    /* Buttons */
    .stButton>button {
        background-color: #4caf50;
        color: white;
        font-weight: bold;
        border-radius: 12px;
        transition: 0.3s;
    }
    .stButton>button:hover {
        background-color: #2e7d32;
        transform: scale(1.05);
    }

    /* Slider styling */
    .stSlider>div>div>div>div>div { color: #1b5e20; }
    </style>
""", unsafe_allow_html=True)

# --- Title & Subtitle ---
st.markdown("<div class='title'>💚 AI Mental Health Chatbot</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>A safe space for early screening & support</div>", unsafe_allow_html=True)

# --- Sidebar ---
st.sidebar.title("🌿 Resources & Helplines")
st.sidebar.subheader("📞 Helplines (India)")
st.sidebar.markdown("""
- **AASRA**: +91-9820466726  
- **iCALL**: +91-9152987821  
- **Snehi**: +91-9582208181
""")
st.sidebar.subheader("🧘 Wellness Tips")
st.sidebar.markdown("""
- 🌬 Deep breathing: Inhale 4s, hold 4s, exhale 6s  
- 🚶 Short walk in nature  
- ✍️ Write 3 good things daily  
- 📵 Limit social media if it worsens mood
""")
st.sidebar.subheader("📖 Useful Links")
st.sidebar.markdown("""
- [🌍 WHO Mental Health](https://www.who.int/health-topics/mental-health)  
- [🧘 Mindfulness Exercises](https://www.mindful.org/category/mindfulness-practice/)  
- [💬 BetterHelp Therapy](https://www.betterhelp.com/)  
""")

# --- Session State ---
if "messages" not in st.session_state: st.session_state["messages"] = []
if "sentiments" not in st.session_state: st.session_state["sentiments"] = []
if "ended" not in st.session_state: st.session_state["ended"] = False

# --- Opening message ---
if not st.session_state["messages"]:
    st.session_state["messages"].append(("Bot", "🌸 Hello, friend! I’m here to listen and support you. This is a safe space—feel free to share whatever’s on your mind."))

# --- Daily Check-in ---
if st.button("🌱 Daily Check-in"):
    today = datetime.date.today().strftime("%B %d, %Y")
    st.session_state["messages"].append(("Bot", f"🌞 Good day! Today is {today}. How are you feeling?"))

# --- Chat Input ---
if not st.session_state["ended"]:
    user_input = st.chat_input("💭 Share what’s on your mind...")
    if user_input:
        if user_input.lower() in ["bye", "exit", "quit"]:
            st.session_state["messages"].append(("Bot","👋 Thank you for opening up today. Remember, you are not alone. 🌱 Before you go, could you rate this session (1–5)?"))
            st.session_state["ended"] = True
        else:
            category, sentiment = model.analyze_message(user_input)
            reply = model.get_response(category, sentiment)
            st.session_state["messages"].append(("You", user_input))
            st.session_state["messages"].append(("Bot", reply))
            st.session_state["sentiments"].append(sentiment)

# --- End Session Button ---
if not st.session_state["ended"]:
    if st.button("👋 End Session"):
        st.session_state["messages"].append(("Bot","🌱 Thank you for spending time here today. I hope this chat brought you some comfort. 💚 Remember, you are stronger than you think. Before you leave, could you share a rating (1–5) for how this conversation felt for you?"))
        st.session_state["ended"] = True

# --- Display Messages ---
for sender, msg in st.session_state["messages"]:
    if sender == "You":
        st.markdown(f"<div class='user-msg'>🧑‍💻 {msg}</div>", unsafe_allow_html=True)
    else:
        st.markdown(f"<div class='bot-msg'>🤖 {msg}</div>", unsafe_allow_html=True)

# --- Rating & Restart ---
if st.session_state["ended"]:
    rating = st.slider("⭐ Please rate this chat (1 = Not helpful, 5 = Very helpful):", 1, 5)
    st.write(f"💚 Thank you for your feedback! You rated this chat: {rating}/5")
    if st.button("🔄 Start New Session"):
        st.session_state.clear()
        st.experimental_rerun()

# --- Mood Trend Chart ---
if st.session_state["sentiments"]:
    st.sidebar.subheader("📊 Mood Trend (Recent Messages)")
    fig, ax = plt.subplots()
    ax.plot(st.session_state["sentiments"], marker="o", linestyle="-", color="#388e3c")
    ax.axhline(0, color="black", linestyle="--", linewidth=1)
    ax.set_title("Sentiment over time", color="#1b5e20")
    ax.set_ylabel("Sentiment Score", color="#1b5e20")
    ax.set_xlabel("Message Number", color="#1b5e20")
    st.sidebar.pyplot(fig)
