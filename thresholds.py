thresholds = {
    "no2": 40,
    "so2": 20,
    "co": 4000,
    "o3": 100,
    "pm2_5": 25,
    "pm10": 50
}

def get_status(value, limit):

    if value < limit * 0.5:
        return "Good", "green"

    elif value < limit:
        return "Moderate", "yellow"

    else:
        return "Poor", "red"