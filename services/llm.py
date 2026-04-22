

# from groq import Groq


# class TripCraftLLM:
#     def __init__(self, token: str):
#         self.client = Groq(api_key=token)

#     # Travel explanation
#     def explain(self, city, weather, distance_info):

#         prompt = f"""
# You are TripCraft, an intelligent travel assistant.

# City: {city}
# Weather: {weather.get('description', 'Not available')}
# Temperature: {weather.get('temperature', 'N/A')} °C
# Distance: {distance_info['distance_km']} km
# Travel Time: {distance_info['time_hours']} hours

# Explain:
# - Is this a good time to visit?
# - Travel tips
# - Best things to do
# """

#         chat = self.client.chat.completions.create(
#             # model="llama3-8b-8192",
#             model="llama-3.1-8b-instant",
#             messages=[{"role": "user", "content": prompt}]
#         )

#         return chat.choices[0].message.content

#     # Chatbot
#     def chat(self, message: str):

#         chat = self.client.chat.completions.create(
#             # model="llama3-8b-8192",
#              model="llama-3.1-8b-instant",
#             messages=[
#                 {"role": "system", "content": "You are TripCraft, a travel assistant for India."},
#                 {"role": "user", "content": message}
#             ]
#         )

#         return chat.choices[0].message.content







from groq import Groq


class TripCraftLLM:
    def __init__(self, token: str):
        if not token:
            raise ValueError("GROQ API key is missing")

        self.client = Groq(api_key=token)
        self.model = "llama-3.1-8b-instant"

    # Travel explanation
    def explain(self, city, weather, distance_info):
        prompt = f"""
You are TripCraft, an intelligent travel assistant.

City: {city}
Weather: {weather.get('description', 'Not available')}
Temperature: {weather.get('temperature', 'N/A')} °C
Distance: {distance_info.get('distance_km', 'N/A')} km
Travel Time: {distance_info.get('time_hours', 'N/A')} hours

Explain:
- Is this a good time to visit?
- Travel tips
- Best things to do
"""

        try:
            chat = self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}]
            )
            return chat.choices[0].message.content

        except Exception as e:
            print("Error in explain():", e)
            return "Unable to fetch travel insights at the moment."

    # Chatbot
    def chat(self, message: str):
        try:
            chat = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are TripCraft, a travel assistant for India."},
                    {"role": "user", "content": message}
                ]
            )
            return chat.choices[0].message.content

        except Exception as e:
            print("Error in chat():", e)
            return "Sorry, I couldn't respond right now."