from location_weather import detect_location, get_weather
from disease_model import predict_disease
from disease_info import disease_info
from medicine_price import get_medicine_price
from dealers import get_dealers
from spray_time import find_best_spray_time


print("Detecting location...")
city, lat, lon = detect_location()

print("Location:", city)

print("\nFetching weather...")
weather = get_weather(lat, lon)

print("Temperature:", weather["temp"])
print("Wind:", weather["wind"])


image_path = input("\nEnter leaf image path: ")

disease = predict_disease(image_path)

print("\nDisease Detected:", disease)

disease = disease.replace("___","__")

info = disease_info.get(disease)

if info:

    print("\n==============================")
    print("Disease Information")
    print("==============================")

    print("Type:", info["type"])

    print("\nRecommended Treatment:")
    for t in info["treatment"]:
        print("-", t)


    print("\n==============================")
    print("Spray Advisory")
    print("==============================")

    safe = True
    reasons = []

    temp = weather["temp"]
    wind = weather["wind"]

    if "temp" in info:
        min_t, max_t = info["temp"]
        if not (min_t <= temp <= max_t):
            safe = False
            reasons.append("Temperature not suitable")

    if "wind" in info:
        if wind > info["wind"]:
            safe = False
            reasons.append("Wind too strong")

    if safe:
        print("Status: SAFE TO SPRAY")
    else:
        print("Status: NOT RECOMMENDED")

    for r in reasons:
        print("-", r)


    print("\n==============================")
    print("Best Spray Time Today")
    print("==============================")

    best_time = find_best_spray_time(weather, info)

    if best_time:
        print("Recommended Spray Window:", best_time)
    else:
        print("No ideal spray window today")


    chemical = info["treatment"][0]

    avg_price, df = get_medicine_price(chemical, city)

    print("\n==============================")
    print("Market Price Estimate")
    print("==============================")

    if avg_price:
        print(f"Average price for {chemical}: ₹{round(avg_price,2)}")
        dose_per_acre = 0.8  # kg typical fungicide dose
        cost = avg_price * dose_per_acre
        print("\nEstimated Treatment Cost per Acre: ₹", round(cost,2))

    else:
        print("Price data not available")

    print("\nOnline Products:\n")
    print(df.to_string(index=False))

else:
    print("\nNo treatment information available.")


print("\n==============================")
print("Nearest Fertilizer Dealers")
print("==============================")

dealers = get_dealers(lat, lon)

for d in dealers:

    print(f"\nDealer: {d['name']}")
    print(f"Area: {d['area']}, {d['district']}")
    print(f"Mobile: {d['mobile']}")
    print(f"Distance: {d['distance']} km")
    print(f"Navigate: {d['map']}")