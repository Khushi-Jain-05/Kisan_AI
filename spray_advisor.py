from datetime import datetime

def check_conditions(disease_data, weather):
    temp     = weather["temp"]
    wind     = weather["wind"]
    now_hour = datetime.now().hour

    temp_min = disease_data.get("spray_temp_min", 10)
    temp_max = disease_data.get("spray_temp_max", 35)
    wind_max = disease_data.get("spray_wind_max", 15)

    safe   = True
    reason = []

    if not (temp_min <= temp <= temp_max):
        safe = False
        reason.append(f"Temp {temp}°C outside range ({temp_min}–{temp_max}°C)")

    if wind > wind_max:
        safe = False
        reason.append(f"Wind {wind} km/h too strong (max {wind_max} km/h)")

    in_morning = 5  <= now_hour <= 9
    in_evening = 16 <= now_hour <= 19
    in_window  = in_morning or in_evening

    if not safe:
        return "NOT RECOMMENDED", ", ".join(reason)

    if not in_window:
        return (
            "NOT RECOMMENDED",
            "Outside spray window — spray in early morning (5–9 AM) or evening (4–7 PM) "
            "for best results and to avoid leaf burn."
        )

    return "SAFE TO SPRAY", "Weather conditions suitable for spraying now."