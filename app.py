
import os
import streamlit as st
from ml.recommender import TravelRecommender
from services.weather import get_weather
from services.routing import get_distance_time
from services.travel_mode import suggest_mode
from services.llm import TripCraftLLM

st.set_page_config(page_title="TripCraft", layout="centered")

st.title("🌍 TripCraft – A Customized Travel Suggestion Chatbot")

# -------------------------------
# Load recommender + LLM
# -------------------------------
bot = TravelRecommender()

# ✅ SAFE: Load API key from environment
llm = TripCraftLLM(os.getenv("GROQ_API_KEY"))

# -------------------------------
# 1️⃣ USER INPUT CITIES (MANUAL)
# -------------------------------
start_city = st.text_input("Enter Starting City")
destination = st.text_input("Enter Destination City")

# -------------------------------
# 2️⃣ VALIDATE CITIES
# -------------------------------
valid_start = False
valid_dest = False

if start_city:
    if start_city in bot.df["city"].values:
        valid_start = True
    else:
        st.warning("⚠️ Starting city not found in dataset.")

if destination:
    if destination in bot.df["city"].values:
        valid_dest = True
    else:
        st.warning("⚠️ Destination city not found in dataset.")

# -------------------------------
# 3️⃣ USER PREFERENCES (SIDEBAR)
# -------------------------------
prefs = {
    "temples": st.sidebar.slider("Temples", 0, 5, 3),
    "water": st.sidebar.slider("Water Bodies", 0, 5, 3),
    "adventure": st.sidebar.slider("Adventure", 0, 5, 3),
    "history": st.sidebar.slider("History", 0, 5, 3),
}

# -------------------------------
# 4️⃣ GET RECOMMENDATION BUTTON
# -------------------------------
if valid_start and valid_dest:
    if st.button("Get Travel Details"):

        try:
            # Get rows from dataset
            src = bot.df[bot.df.city == start_city].iloc[0]
            row = bot.df[bot.df.city == destination].iloc[0]

            st.header(f"Travel Plan: {start_city} ➜ {destination}")

            # 🌤 Weather
            weather = get_weather(destination)
            st.write("🌤 Weather:", weather)

            # 📏 Distance & Time
            dist = get_distance_time(
                src.latitude, src.longitude,
                row.latitude, row.longitude
            )

            st.write(f"📏 Distance: {dist.get('distance_km', 'N/A')} km")
            st.write(f"⏱ Travel Time: {dist.get('time_hours', 'N/A')} hrs")

            # 🚗 Travel mode suggestion
            st.write(f"🚗 Best Travel Mode: {suggest_mode(dist.get('distance_km'))}")

            # 🏨 Hotels
            st.write("🏨 Affordable Hotels:", row.get("affordable_hotels", "Not available"))
            st.write("🏨 Luxury Hotels:", row.get("luxury_hotels", "Not available"))

            # 🤖 AI explanation
            st.subheader("AI Travel Advice")
            st.info(llm.explain(destination, weather, dist))

        except Exception as e:
            st.error(f"Error generating travel plan: {e}")

# -------------------------------
# 5️⃣ CHATBOT SECTION
# -------------------------------
st.divider()
st.subheader("💬 Ask TripCraft Anything")

msg = st.chat_input("Type your travel question...")

if msg:
    st.chat_message("user").write(msg)

    try:
        reply = llm.chat(msg)
        st.chat_message("assistant").write(reply)
    except Exception as e:
        st.error(f"Chat error: {e}")