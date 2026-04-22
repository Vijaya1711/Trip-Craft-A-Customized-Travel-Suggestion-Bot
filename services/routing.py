import requests


def get_distance_time(src_lat, src_lon, dst_lat, dst_lon):
    url = f"http://router.project-osrm.org/route/v1/driving/{src_lon},{src_lat};{dst_lon},{dst_lat}?overview=false"

    try:
        res = requests.get(url).json()
        dist_km = res["routes"][0]["distance"] / 1000
        time_hr = res["routes"][0]["duration"] / 3600
        return {"distance_km": round(dist_km, 2), "time_hours": round(time_hr, 2)}
    except:
        return {"distance_km": None, "time_hours": None}
