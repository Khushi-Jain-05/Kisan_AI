from serpapi import GoogleSearch
import pandas as pd
import re

SERPAPI_KEY = "53650350120c7e37296e7dab38c2357040836aefa7ef54b7938fe61321ee5e68"

def extract_price(text):
    """Extract ₹ price from text"""
    if text:
        match = re.search(r"₹\s?([\d,]+)", text)
        if match:
            return float(match.group(1).replace(",", ""))
    return None


def get_medicine_price(chemical, city):

    params = {
        "engine": "google",
        "q": f"{chemical} fungicide price India buy online",
        "location": city,
        "google_domain": "google.co.in",
        "gl": "in",
        "hl": "en",
        "api_key": SERPAPI_KEY
    }

    search = GoogleSearch(params)
    results = search.get_dict()

    products = results.get("shopping_results", [])

    rows = []
    prices = []

    # -------- CASE 1: Shopping results available --------
    if products:
        for p in products:

            title = p.get("title")
            price = p.get("price")
            vendor = p.get("source")
            link = p.get("link")

            if price:
                price_val = float(price.replace("₹","").replace(",",""))
                prices.append(price_val)
            else:
                price_val = None

            rows.append([title, price_val, vendor, link])

    # -------- CASE 2: Use organic results --------
    else:

        products = results.get("organic_results", [])

        for p in products:

            title = p.get("title")
            snippet = p.get("snippet")
            link = p.get("link")
            vendor = p.get("source")

            price_val = extract_price(snippet)

            if price_val:
                prices.append(price_val)

            rows.append([title, price_val, vendor, link])

    df = pd.DataFrame(rows, columns=["Product Name","Price (₹)","Vendor","Link"])

    avg_price = sum(prices)/len(prices) if prices else None

    return avg_price, df