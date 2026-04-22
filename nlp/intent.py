from rake_nltk import Rake


def detect_intent(text):
    text = text.lower()

    if "weather" in text:
        return "weather"
    if "near" in text or "nearby" in text:
        return "nearby"
    if "hotel" in text:
        return "hotel"
    if "recommend" in text or "trip" in text:
        return "recommend"

    return "chat"
