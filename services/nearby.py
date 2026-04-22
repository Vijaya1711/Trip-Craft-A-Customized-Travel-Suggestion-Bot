from config import MAX_DAILY_VISIT_HOURS


def get_nearby(df, start_city):
    nearby = df[df["time_hours"] <= MAX_DAILY_VISIT_HOURS]
    return nearby["city"].tolist()
