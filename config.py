# # ==============================
# # config.py
# # Central configuration file
# # ==============================
# from dotenv import load_dotenv
# load_dotenv()

# import os

# # ------------------------------
# # API KEYS
# # ------------------------------


# # OpenWeatherMap API key




# # Hugging Face API token (from environment)
# HF_API_TOKEN = os.getenv("HF_API_TOKEN")

# # Hugging Face model

# OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")
# GROQ_API_KEY = os.getenv("GROQ_API_KEY")
# HF_TOKEN = os.getenv("HF_TOKEN")





# # 
# # ------------------------------
# # MACHINE LEARNING (KNN)
# # ------------------------------

# FEATURES = [
#     "temples",
#     "water",
#     "adventure",
#     "history"
# ]

# KNN_NEIGHBORS = 5


# # ------------------------------
# # TRAVEL LOGIC RULES
# # ------------------------------

# ROAD_RAIL_LIMIT_KM = 400
# MAX_DAILY_VISIT_HOURS = 8












# ==============================
# config.py
# Central configuration file
# ==============================

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# ------------------------------
# API KEYS (SAFE - from .env)
# ------------------------------
OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
HF_API_TOKEN = os.getenv("HF_API_TOKEN")

# Optional: Validate keys (recommended)
if not GROQ_API_KEY:
    print("⚠️ Warning: GROQ_API_KEY is not set")

if not OPENWEATHER_API_KEY:
    print("⚠️ Warning: OPENWEATHER_API_KEY is not set")

# ------------------------------
# MACHINE LEARNING (KNN)
# ------------------------------
FEATURES = [
    "temples",
    "water",
    "adventure",
    "history"
]

KNN_NEIGHBORS = 5

# ------------------------------
# TRAVEL LOGIC RULES
# ------------------------------
ROAD_RAIL_LIMIT_KM = 400
MAX_DAILY_VISIT_HOURS = 8