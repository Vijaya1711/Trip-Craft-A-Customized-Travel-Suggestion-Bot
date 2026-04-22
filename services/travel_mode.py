from config import ROAD_RAIL_LIMIT_KM


def suggest_mode(distance):
    if distance is None:
        return "Unknown"

    if distance < ROAD_RAIL_LIMIT_KM:
        return "Road / Rail 🚗🚆"
    return "Air ✈️"
