# services/traffic.py

# import requests

# def get_distance_time(src_lat, src_lon, dst_lat, dst_lon):
#     url = (
#         f"http://router.project-osrm.org/route/v1/driving/"
#         f"{src_lon},{src_lat};{dst_lon},{dst_lat}"
#     )

#     res = requests.get(url).json()
#     route = res["routes"][0]

#     return {
#         "distance_km": round(route["distance"] / 1000, 2),
#         "time_hours": round(route["duration"] / 3600, 2)
#     }












# services/traffic.py

import requests

def get_traffic_time(src_lat, src_lon, dst_lat, dst_lon):

    url = (
        f"http://router.project-osrm.org/route/v1/driving/"
        f"{src_lon},{src_lat};{dst_lon},{dst_lat}"
    )

    try:
        res = requests.get(url).json()

        route = res["routes"][0]

        distance_km = round(route["distance"] / 1000, 2)
        duration_hours = round(route["duration"] / 3600, 2)

        return {
            "distance_km": distance_km,
            "time_hours": duration_hours
        }

    except Exception:
        return {
            "distance_km": 0,
            "time_hours": 0
        }
    



    


# # services/traffic.py

# import requests
# from config import ORS_API_KEY


# def get_traffic_time(src_lat, src_lon, dst_lat, dst_lon):
#     """
#     Returns:
#         distance_km
#         duration_hours (traffic aware)
#     """

#     url = "https://api.openrouteservice.org/v2/directions/driving-car"

#     headers = {
#         "Authorization": ORS_API_KEY,
#         "Content-Type": "application/json",
#     }

#     body = {
#         "coordinates": [
#             [src_lon, src_lat],
#             [dst_lon, dst_lat],
#         ]
#     }

#     try:
#         res = requests.post(url, json=body, headers=headers).json()

#         summary = res["routes"][0]["summary"]

#         distance_km = round(summary["distance"] / 1000, 2)
#         duration_hours = round(summary["duration"] / 3600, 2)

#         return {
#             "distance_km": distance_km,
#             "time_hours": duration_hours,
#         }

#     except Exception:
#         return {
#             "distance_km": 0,
#             "time_hours": 0,
#         }



# services/traffic.py

# import requests
# from config import ORS_API_KEY


# def get_traffic_time(src_lat, src_lon, dst_lat, dst_lon):

#     url = "https://api.openrouteservice.org/v2/directions/driving-car"

#     headers = {
#         "Authorization": ORS_API_KEY,
#         "Content-Type": "application/json"
#     }

#     body = {
#         "coordinates": [
#             [src_lon, src_lat],
#             [dst_lon, dst_lat]
#         ]
#     }

#     try:
#         response = requests.post(url, json=body, headers=headers)
#         data = response.json()

#         if "routes" not in data:
#             return {
#                 "distance_km": 0,
#                 "time_hours": 0
#             }

#         summary = data["routes"][0]["summary"]

#         distance_km = round(summary["distance"] / 1000, 2)
#         duration_hours = round(summary["duration"] / 3600, 2)

#         return {
#             "distance_km": distance_km,
#             "time_hours": duration_hours
#         }

#     except Exception as e:
#         print("Traffic API error:", e)

#         return {
#             "distance_km": 0,
#             "time_hours": 0
#         }