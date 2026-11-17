from datetime import datetime, timedelta

PREFIXES = {
    "en": {"now": "Now",       "today": "Today",    "tomorrow": "Tomorrow"},
    "kn": {"now": "ಇಪ್ಪೋಲೇ",  "today": "ಇಂದು",     "tomorrow": "ನಾಳೆ"},
}

def find_best_spray_time(weather, info, lang="en"):
    hourly   = weather.get("hourly", {})
    temps    = hourly.get("temperature_2m", [])
    winds    = hourly.get("windspeed_10m", [])
    humidity = hourly.get("relativehumidity_2m", [])
    times    = hourly.get("time", [])

    if not times:
        return None

    # Thresholds from disease_info
    temp_min = info.get("spray_temp_min", 10)
    temp_max = info.get("spray_temp_max", 35)
    wind_max = info.get("spray_wind_max", 15)
    rh_min   = info.get("spray_rh_min",  40)
    rh_max   = info.get("spray_rh_max",  90)

    now          = datetime.now()
    current_hour = now.hour
    today_date   = now.strftime("%Y-%m-%d")

    # ── Check each spray-window hour and record WHY it fails ─────────────────
    def get_valid_windows(target_date, skip_past=False):
        valid_hours  = []
        failed_hours = []   # (hour, reason) for debugging

        for i, time_str in enumerate(times):
            try:
                date_part = time_str.split("T")[0]
                hour      = int(time_str.split("T")[1][:2])
            except (IndexError, ValueError):
                continue

            if date_part != target_date:
                continue

            # Skip hours that have FULLY passed (current hour is still usable)
            if skip_past and hour < current_hour:
                continue

            # Only morning (5–9) or evening (16–19)
            if not (5 <= hour <= 9 or 16 <= hour <= 19):
                continue

            temp = temps[i]    if i < len(temps)    else None
            wind = winds[i]    if i < len(winds)    else None
            rh   = humidity[i] if i < len(humidity) else None

            if temp is None or wind is None:
                failed_hours.append((hour, "missing data"))
                continue

            # Collect individual failure reasons
            reasons = []
            if not (temp_min <= temp <= temp_max):
                reasons.append(f"temp {temp}°C outside {temp_min}–{temp_max}")
            if wind > wind_max:
                reasons.append(f"wind {wind} > {wind_max} km/h")
            if rh is not None and not (rh_min <= rh <= rh_max):
                reasons.append(f"RH {rh}% outside {rh_min}–{rh_max}")

            if reasons:
                failed_hours.append((hour, ", ".join(reasons)))
            else:
                valid_hours.append(hour)

        return sorted(set(valid_hours)), failed_hours

    def fmt12(hour):
        period = "AM" if hour < 12 else "PM"
        h12    = hour % 12 or 12
        return f"{h12}:00 {period}"

    def best_window(valid_hours):
        """Return the longest contiguous block of valid hours."""
        if not valid_hours:
            return None
        best_start = best_end = cur_start = cur_end = valid_hours[0]

        for h in valid_hours[1:]:
            if h == cur_end + 1:
                cur_end = h
            else:
                if (cur_end - cur_start) > (best_end - best_start):
                    best_start, best_end = cur_start, cur_end
                cur_start = cur_end = h

        if (cur_end - cur_start) > (best_end - best_start):
            best_start, best_end = cur_start, cur_end

        return f"{fmt12(best_start)} - {fmt12(best_end + 1)}"  # +1 = end of that hour

    p = PREFIXES.get(lang, PREFIXES["en"])

    # ── Try today first ───────────────────────────────────────────────────────
    today_hours, today_failures = get_valid_windows(today_date, skip_past=True)

    # DEBUG — remove these prints once confirmed working
    print(f"[spray_time] current_hour={current_hour}  "
          f"thresholds: temp={temp_min}–{temp_max}°C  "
          f"wind≤{wind_max}  RH={rh_min}–{rh_max}%")
    if today_failures:
        print("[spray_time] Today's window failures:")
        for hour, reason in today_failures:
            print(f"  {fmt12(hour)} → {reason}")
    print(f"[spray_time] Today valid hours: {today_hours}")

    window = best_window(today_hours)
    if window:
        in_window = any(h == current_hour for h in today_hours)
        prefix    = p["now"] if in_window else p["today"]
        return f"{prefix} {window}"

    # ── Nothing left today — try tomorrow ────────────────────────────────────
    tomorrow_date         = (now + timedelta(days=1)).strftime("%Y-%m-%d")
    tomorrow_hours, _     = get_valid_windows(tomorrow_date, skip_past=False)
    print(f"[spray_time] Tomorrow valid hours: {tomorrow_hours}")

    window = best_window(tomorrow_hours)
    if window:
        return f"{p['tomorrow']} {window}"

    return None