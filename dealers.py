import pandas as pd
import math


# -------- HAVERSINE DISTANCE FUNCTION --------
def haversine(lat1, lon1, lat2, lon2):

    R = 6371  # Earth radius in km

    lat1, lon1, lat2, lon2 = map(math.radians,
                                 [lat1, lon1, lat2, lon2])

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = (math.sin(dlat/2)**2 +
         math.cos(lat1) * math.cos(lat2) *
         math.sin(dlon/2)**2)

    c = 2 * math.asin(math.sqrt(a))

    return R * c


# -------- GET NEAREST DEALERS --------
def get_dealers(user_lat, user_lon):

    df = pd.read_csv(
        "karnataka_dealers_with_coordinates_final_without_null.csv"
    )

    # remove rows without coordinates
    df = df.dropna(subset=["Latitude", "Longitude"])

    # calculate distance
    df["Distance_km"] = df.apply(
        lambda row: haversine(
            user_lat,
            user_lon,
            row["Latitude"],
            row["Longitude"]
        ),
        axis=1
    )

    # nearest 5
    nearest = df.sort_values("Distance_km").head(5)

    dealers_list = []

    for _, row in nearest.iterrows():

        maps_link = f"https://www.google.com/maps?q={row['Latitude']},{row['Longitude']}"

        dealers_list.append({
            "name": row["Dealer_Name"],
            "area": row["Area"],
            "district": row["District"],
            "mobile": row["Mobile"],
            "distance": round(row["Distance_km"], 2),
            "map": maps_link
        })

    return dealers_list