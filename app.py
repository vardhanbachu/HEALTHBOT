import streamlit as st
from textblob import TextBlob
import random
import nltk

# ---- NLTK setup ----
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

st.set_page_config(page_title="💬 Mental Health Companion", page_icon="💬", layout="centered")
st.title("💬 Mental Health Companion Chatbot")

# ---- Responses and tips ----
responses = {
    "happy": ["Keep smiling 😄", "Spread the joy! 🎉"],
    "sad": ["Take a deep breath 🌸", "Storms pass, hang in there! 🌦"],
    "angry": ["Breathe deeply 🌬", "Release your anger safely! 🥊"],
    "tired": ["Rest and recharge 😴", "Take a short walk 🚶‍♀"],
    "calm": ["Enjoy the serenity 🌿", "Maybe meditate 🧘"],
    "lonely": ["You are not alone 💛", "Interact with your virtual friend 🐶"]
}

tips = [
    "Focus on breathing for 5 minutes 🌬",
    "Listen to calming music 🎧",
    "Write 3 things you're grateful for ✍",
    "Stretch your body gently 🤸"
]

# ---- Session state ----
if "mood" not in st.session_state: st.session_state.mood = None
if "game_active" not in st.session_state: st.session_state.game_active = False

# Game-specific states
if "happy_balloons" not in st.session_state: st.session_state.happy_balloons = []
if "sad_plant_stage" not in st.session_state: st.session_state.sad_plant_stage = 0
if "angry_hits" not in st.session_state: st.session_state.angry_hits = 0
if "tired_clicks" not in st.session_state: st.session_state.tired_clicks = 0
if "calm_step" not in st.session_state: st.session_state.calm_step = 0
if "lonely_pet_pos" not in st.session_state: st.session_state.lonely_pet_pos = random.randint(0,4)
if "lonely_pet_row" not in st.session_state: st.session_state.lonely_pet_row = 0

# ---- Mood detection ----
def detect_mood(text):
    if not text.strip(): return None
    polarity = TextBlob(text).sentiment.polarity
    low = text.lower()
    if polarity > 0.3: return "happy"
    elif polarity < -0.3: return "sad"
    elif any(w in low for w in ["angry","mad","furious"]): return "angry"
    elif any(w in low for w in ["tired","sleepy","exhausted"]): return "tired"
    elif any(w in low for w in ["lonely","alone"]): return "lonely"
    else: return "calm"

# ---- Animated Mini-Games ----
def happy_game():
    st.subheader("🎈 Happy Balloon Pop")
    st.caption("Click balloons to pop them! Balloons float upwards.")

    # Add new balloons if less than 5
    if len(st.session_state.happy_balloons) < 5:
        st.session_state.happy_balloons.append(random.randint(0,4))

    # Display balloons in rows (simulate floating)
    for row, pos in enumerate(st.session_state.happy_balloons):
        cols = st.columns(5)
        for i, col in enumerate(cols):
            if i == pos and col.button("🎈", key=f"happy_{row}_{i}"):
                st.session_state.happy_balloons.pop(row)
                break
            else:
                col.markdown(" ")
    st.write(f"Popped balloons: {5 - len(st.session_state.happy_balloons)}")

def sad_game():
    st.subheader("🌱 Sad Plant Care")
    st.caption("Water your plant to help it grow!")
    stages = ["🌱","🌿","🌾","🌻","🌳"]
    font_sizes = ["30px","35px","40px","50px","60px"]
    if st.button("💧 Water Plant", key=f"sad_water_{st.session_state.sad_plant_stage}"):
        st.session_state.sad_plant_stage = min(st.session_state.sad_plant_stage+1, len(stages)-1)
    emoji_count = st.session_state.sad_plant_stage + 1
    plant_line = stages[st.session_state.sad_plant_stage]*emoji_count
    st.markdown(f"<h1 style='font-size:{font_sizes[st.session_state.sad_plant_stage]}; text-align:center'>{plant_line}</h1>", unsafe_allow_html=True)
    if st.session_state.sad_plant_stage == len(stages)-1:
        st.success("Your plant is fully grown! 🌸")

def angry_game():
    st.subheader("🥊 Angry Punch Bag")
    st.caption("Hit the moving target to release your anger!")
    cols = st.columns(5)
    active = random.randint(0,4)
    for i,col in enumerate(cols):
        if i==active and col.button("🥊", key=f"angry_{i}_{st.session_state.angry_hits}"):
            st.session_state.angry_hits += 1
        else:
            col.markdown(" ")
    st.write(f"Hits: {st.session_state.angry_hits}")
    st.progress(min(st.session_state.angry_hits/10,1.0))

def tired_game():
    st.subheader("🛌 Relax Puzzle")
    st.caption("Click calm emojis mindfully to relax!")
    cols = st.columns(5)
    for i,col in enumerate(cols):
        if col.button(random.choice(["💆","💤","🧘"]), key=f"tired_{i}_{st.session_state.tired_clicks}"):
            st.session_state.tired_clicks += 1
    st.write(f"Relax clicks: {st.session_state.tired_clicks}")

def calm_game():
    st.subheader("🧘 Calm Breathing Exercise")
    steps = ["Inhale 🌬","Hold ✋","Exhale 🌿"]
    step = steps[st.session_state.calm_step % 3]
    size = 30 + (st.session_state.calm_step % 3)*10
    st.markdown(f"<h2 style='font-size:{size}px; text-align:center'>{step}</h2>", unsafe_allow_html=True)
    if st.button("Next Step", key=f"calm_{st.session_state.calm_step}"):
        st.session_state.calm_step += 1
        if st.session_state.calm_step %3==0:
            st.success("Breathing cycle complete!")

def lonely_game():
    st.subheader("🐶 Virtual Pet")
    st.caption("Click the pet to make it jump!")
    cols = st.columns(5)
    for i,col in enumerate(cols):
        if i == st.session_state.lonely_pet_pos:
            if col.button("🐶", key=f"lonely_{i}_{st.session_state.lonely_pet_row}"):
                st.session_state.lonely_pet_pos = random.randint(0,4)
                st.session_state.lonely_pet_row = random.randint(0,3)
        else:
            col.markdown(" ")
    st.markdown("<br>"*st.session_state.lonely_pet_row, unsafe_allow_html=True)
    st.write("Your pet is happy! 💛")

# ---- Mapping ----
games = {
    "happy": happy_game,
    "sad": sad_game,
    "angry": angry_game,
    "tired": tired_game,
    "calm": calm_game,
    "lonely": lonely_game
}

# ---- Interface ----
if not st.session_state.game_active:
    user_input = st.text_area("Share your thoughts:", "")
    if st.button("Analyze Mood"):
        mood = detect_mood(user_input)
        if mood:
            st.session_state.mood = mood
            st.session_state.game_active = True
        else:
            st.warning("Please enter some thoughts to detect mood.")
else:
    st.markdown(f"### Detected Mood: {st.session_state.mood.capitalize()}")
    st.write(random.choice(responses[st.session_state.mood]))
    st.write("💡 Tip:", random.choice(tips))
    st.divider()
    st.subheader("Mini-Game 🎮")
    games[st.session_state.mood]()

    # Back button
    if st.button("🔙 Back to Share Your Thoughts"):
        st.session_state.game_active = False
        st.session_state.mood = None
        st.session_state.happy_balloons = []
        st.session_state.sad_plant_stage = 0
        st.session_state.angry_hits = 0
        st.session_state.tired_clicks = 0
        st.session_state.calm_step = 0
        st.session_state.lonely_pet_pos = random.randint(0,4)
        st.session_state.lonely_pet_row = 0