import streamlit as st
import torch
import timm
from torchvision import transforms
from PIL import Image

# ── page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Kisan AI – Crop Disease Advisor",
    page_icon="🌿",
    layout="wide",
)

TRANSLATIONS = {
    "en": {
        "app_title": "Kisan AI",
        "app_subtitle": "Crop Disease Detection & Smart Spray Advisory for Indian Farmers",
        "switch_lang": "Switch to ಕನ್ನಡ",
        "section_location": "📍 Location & Weather",
        "auto_detect": "🔍 Auto-detect",
        "enter_manually": "✏️ Enter manually",
        "detecting": "Detecting your location...",
        "location_permission": "📡 Waiting for browser location permission...",
        "enter_city": "Enter city name",
        "city_placeholder": "e.g. Bengaluru, Mumbai, Delhi...",
        "btn_get_weather": "🌤 Get Weather for City",
        "fetching_weather": "Fetching weather for",
        "city_not_found": "City not found. Try a different spelling.",
        "weather_error": "Weather error",
        "enter_city_warning": "Please enter a city name.",
        "temperature": "🌡 Temperature",
        "wind_speed": "💨 Wind Speed",
        "city_label": "📍 City",
        "section_leaf": "🍃 Upload Leaf Image",
        "upload_prompt": "Upload a clear photo of the affected leaf",
        "analysing": "🔬 Analysing disease...",
        "model_error": "Model error",
        "detected_condition": "Detected Condition",
        "healthy_badge": "✅ Healthy",
        "disease_badge": "⚠️ Disease Detected",
        "recommended_treatment": "Recommended Treatment",
        "section_spray": "🌤 Spray Advisory",
        "advisory_status": "Advisory Status",
        "safe_to_spray": "✅ SAFE TO SPRAY",
        "not_recommended": "🚫 NOT RECOMMENDED",
        "best_spray_window": "⏰ Best Spray Window",
        "no_window": "No suitable window found",
        "section_price": "🛒 Market Price Estimate",
        "btn_fetch_prices": "💰 Fetch Medicine Prices",
        "searching_prices": "Searching prices for",
        "price_error": "Price fetch error",
        "no_treatment_needed": "No chemical treatment required for this condition.",
        "results_for": "Results for:",
        "avg_price": "Average Price",
        "cost_per_acre": "Est. Cost / Acre",
        "online_products": "Online Products",
        "product_col": "Product",
        "price_col": "Price",
        "vendor_col": "Vendor",
        "section_dealers": "🏪 Nearest Fertilizer Dealers",
        "btn_find_dealers": "📍 Find Dealers Near Me",
        "locating": "Locating nearest dealers...",
        "dealer_error": "Dealer lookup error",
        "no_dealers": "No dealers found nearby.",
        "detect_first": "👆 Please auto-detect your location first to find nearby dealers.",
        "open_maps": "🗺 Open in Maps →",
        "km_away": "km away",
        "footer": "KISAN AI · CROP DISEASE ADVISOR · POWERED BY VISION TRANSFORMER",
        "btn_voice": "🔊 Read Summary Aloud",
        "voice_intro": "Speaks disease, treatment, spray advisory, price & cost in your language.",
        "voice_speaking": "🔊 Speaking...",
        "voice_no_data": "Upload a leaf image first to get a voice summary.",
        "voice_label_disease": "Disease detected",
        "voice_label_healthy": "The plant is healthy. No treatment needed.",
        "voice_label_treatment": "Recommended treatment",
        "voice_label_spray": "Spray advisory",
        "voice_label_window": "Best spray time",
        "voice_label_price": "Average medicine price",
        "voice_label_cost": "Estimated cost per acre",
        "voice_lang_code": "en-IN",
    },
    "kn": {
        "app_title": "ಕಿಸಾನ್ AI",
        "app_subtitle": "ಭಾರತೀಯ ರೈತರಿಗಾಗಿ ಬೆಳೆ ರೋಗ ಪತ್ತೆ ಮತ್ತು ಸ್ಮಾರ್ಟ್ ಸ್ಪ್ರೇ ಸಲಹೆ",
        "switch_lang": "Switch to English",
        "section_location": "📍 ಸ್ಥಳ ಮತ್ತು ಹವಾಮಾನ",
        "auto_detect": "🔍 ಸ್ವಯಂ ಪತ್ತೆ",
        "enter_manually": "✏️ ಕೈಯಾರೆ ನಮೂದಿಸಿ",
        "detecting": "ಸ್ಥಳ ಪತ್ತೆ ಮಾಡಲಾಗುತ್ತಿದೆ...",
        "location_permission": "📡 ಬ್ರೌಸರ್ ಸ್ಥಳ ಅನುಮತಿಗಾಗಿ ಕಾಯಲಾಗುತ್ತಿದೆ...",
        "enter_city": "ನಗರದ ಹೆಸರು ನಮೂದಿಸಿ",
        "city_placeholder": "ಉದಾ: ಬೆಂಗಳೂರು, ಮೈಸೂರು, ಹುಬ್ಬಳ್ಳಿ...",
        "btn_get_weather": "🌤 ನಗರದ ಹವಾಮಾನ ತೆಗೆದುಕೊಳ್ಳಿ",
        "fetching_weather": "ಹವಾಮಾನ ಪಡೆಯಲಾಗುತ್ತಿದೆ",
        "city_not_found": "ನಗರ ಕಂಡುಬಂದಿಲ್ಲ. ಬೇರೆ ಕಾಗುಣಿತ ಪ್ರಯತ್ನಿಸಿ.",
        "weather_error": "ಹವಾಮಾನ ದೋಷ",
        "enter_city_warning": "ದಯವಿಟ್ಟು ನಗರದ ಹೆಸರು ನಮೂದಿಸಿ.",
        "temperature": "🌡 ತಾಪಮಾನ",
        "wind_speed": "💨 ಗಾಳಿ ವೇಗ",
        "city_label": "📍 ನಗರ",
        "section_leaf": "🍃 ಎಲೆಯ ಚಿತ್ರ ಅಪ್‌ಲೋಡ್ ಮಾಡಿ",
        "upload_prompt": "ಬಾಧಿತ ಎಲೆಯ ಸ್ಪಷ್ಟ ಫೋಟೋ ಅಪ್‌ಲೋಡ್ ಮಾಡಿ",
        "analysing": "🔬 ರೋಗ ವಿಶ್ಲೇಷಿಸಲಾಗುತ್ತಿದೆ...",
        "model_error": "ಮಾದರಿ ದೋಷ",
        "detected_condition": "ಪತ್ತೆಯಾದ ಸ್ಥಿತಿ",
        "healthy_badge": "✅ ಆರೋಗ್ಯಕರ",
        "disease_badge": "⚠️ ರೋಗ ಪತ್ತೆಯಾಗಿದೆ",
        "recommended_treatment": "ಶಿಫಾರಸು ಮಾಡಿದ ಚಿಕಿತ್ಸೆ",
        "section_spray": "🌤 ಸ್ಪ್ರೇ ಸಲಹೆ",
        "advisory_status": "ಸಲಹೆ ಸ್ಥಿತಿ",
        "safe_to_spray": "✅ ಸ್ಪ್ರೇ ಮಾಡಲು ಸುರಕ್ಷಿತ",
        "not_recommended": "🚫 ಶಿಫಾರಸು ಮಾಡಲಾಗಿಲ್ಲ",
        "best_spray_window": "⏰ ಅತ್ಯುತ್ತಮ ಸ್ಪ್ರೇ ಸಮಯ",
        "no_window": "ಸೂಕ್ತ ಸಮಯ ಸಿಗಲಿಲ್ಲ",
        "section_price": "🛒 ಮಾರುಕಟ್ಟೆ ಬೆಲೆ ಅಂದಾಜು",
        "btn_fetch_prices": "💰 ಔಷಧ ಬೆಲೆ ಪಡೆಯಿರಿ",
        "searching_prices": "ಬೆಲೆ ಹುಡುಕಲಾಗುತ್ತಿದೆ",
        "price_error": "ಬೆಲೆ ದೋಷ",
        "no_treatment_needed": "ಈ ಸ್ಥಿತಿಗೆ ರಾಸಾಯನಿಕ ಚಿಕಿತ್ಸೆ ಅಗತ್ಯವಿಲ್ಲ.",
        "results_for": "ಫಲಿತಾಂಶಗಳು:",
        "avg_price": "ಸರಾಸರಿ ಬೆಲೆ",
        "cost_per_acre": "ಪ್ರತಿ ಎಕರೆ ಅಂದಾಜು ವೆಚ್ಚ",
        "online_products": "ಆನ್‌ಲೈನ್ ಉತ್ಪನ್ನಗಳು",
        "product_col": "ಉತ್ಪನ್ನ",
        "price_col": "ಬೆಲೆ",
        "vendor_col": "ಮಾರಾಟಗಾರ",
        "section_dealers": "🏪 ಹತ್ತಿರದ ರಸಗೊಬ್ಬರ ಡೀಲರ್‌ಗಳು",
        "btn_find_dealers": "📍 ಹತ್ತಿರದ ಡೀಲರ್‌ಗಳನ್ನು ಹುಡುಕಿ",
        "locating": "ಹತ್ತಿರದ ಡೀಲರ್‌ಗಳನ್ನು ಪತ್ತೆ ಮಾಡಲಾಗುತ್ತಿದೆ...",
        "dealer_error": "ಡೀಲರ್ ದೋಷ",
        "no_dealers": "ಹತ್ತಿರದಲ್ಲಿ ಡೀಲರ್‌ಗಳು ಕಂಡುಬಂದಿಲ್ಲ.",
        "detect_first": "👆 ಮೊದಲು ಸ್ಥಳ ಪತ್ತೆ ಮಾಡಿ.",
        "open_maps": "🗺 ನಕ್ಷೆಯಲ್ಲಿ ತೆರೆಯಿರಿ →",
        "km_away": "ಕಿ.ಮೀ ದೂರ",
        "footer": "ಕಿಸಾನ್ AI · ಬೆಳೆ ರೋಗ ಸಲಹೆಗಾರ · ವಿಷನ್ ಟ್ರಾನ್ಸ್‌ಫಾರ್ಮರ್ ಚಾಲಿತ",
        "btn_voice": "🔊 ಸಾರಾಂಶ ಓದಿ ಹೇಳಿ",
        "voice_intro": "ರೋಗ, ಚಿಕಿತ್ಸೆ, ಸ್ಪ್ರೇ ಸ್ಥಿತಿ, ಬೆಲೆ ಮತ್ತು ವೆಚ್ಚ — ಕನ್ನಡದಲ್ಲಿ ಓದುತ್ತದೆ.",
        "voice_speaking": "🔊 ಮಾತನಾಡುತ್ತಿದೆ...",
        "voice_no_data": "ಧ್ವನಿ ಸಾರಾಂಶಕ್ಕಾಗಿ ಮೊದಲು ಎಲೆ ಚಿತ್ರ ಅಪ್‌ಲೋಡ್ ಮಾಡಿ.",
        "voice_label_disease": "ಪತ್ತೆಯಾದ ರೋಗ",
        "voice_label_healthy": "ಗಿಡವು ಆರೋಗ್ಯಕರವಾಗಿದೆ. ಚಿಕಿತ್ಸೆ ಅಗತ್ಯವಿಲ್ಲ.",
        "voice_label_treatment": "ಶಿಫಾರಸು ಮಾಡಿದ ಚಿಕಿತ್ಸೆ",
        "voice_label_spray": "ಸ್ಪ್ರೇ ಸಲಹೆ",
        "voice_label_window": "ಅತ್ಯುತ್ತಮ ಸ್ಪ್ರೇ ಸಮಯ",
        "voice_label_price": "ಸರಾಸರಿ ಔಷಧ ಬೆಲೆ",
        "voice_label_cost": "ಪ್ರತಿ ಎಕರೆ ಅಂದಾಜು ವೆಚ್ಚ",
        "voice_lang_code": "kn-IN",
    }
}

DISEASE_NAMES_KN = {
    "Pepper__bell___Bacterial_spot":                 "ಮೆಣಸಿನಕಾಯಿ – ಬ್ಯಾಕ್ಟೀರಿಯಲ್ ಚುಕ್ಕೆ",
    "Pepper__bell___healthy":                        "ಮೆಣಸಿನಕಾಯಿ – ಆರೋಗ್ಯಕರ",
    "Potato___Early_blight":                         "ಆಲೂಗಡ್ಡೆ – ಆರಂಭಿಕ ಒಣಗು",
    "Potato___healthy":                              "ಆಲೂಗಡ್ಡೆ – ಆರೋಗ್ಯಕರ",
    "Potato___Late_blight":                          "ಆಲೂಗಡ್ಡೆ – ತಡ ಒಣಗು",
    "Tomato__Target_Spot":                           "ಟೊಮೇಟೊ – ಗುರಿ ಚುಕ್ಕೆ",
    "Tomato__Tomato_mosaic_virus":                   "ಟೊಮೇಟೊ – ಮೊಸೈಕ್ ವೈರಸ್",
    "Tomato__Tomato_YellowLeaf__Curl_Virus":         "ಟೊಮೇಟೊ – ಹಳದಿ ಎಲೆ ಸುರುಳಿ ವೈರಸ್",
    "Tomato_Bacterial_spot":                         "ಟೊಮೇಟೊ – ಬ್ಯಾಕ್ಟೀರಿಯಲ್ ಚುಕ್ಕೆ",
    "Tomato_Early_blight":                           "ಟೊಮೇಟೊ – ಆರಂಭಿಕ ಒಣಗು",
    "Tomato_healthy":                                "ಟೊಮೇಟೊ – ಆರೋಗ್ಯಕರ",
    "Tomato_Late_blight":                            "ಟೊಮೇಟೊ – ತಡ ಒಣಗು",
    "Tomato_Leaf_Mold":                              "ಟೊಮೇಟೊ – ಎಲೆ ಅಚ್ಚು",
    "Tomato_Septoria_leaf_spot":                     "ಟೊಮೇಟೊ – ಸೆಪ್ಟೋರಿಯಾ ಎಲೆ ಚುಕ್ಕೆ",
    "Tomato_Spider_mites_Two_spotted_spider_mite":   "ಟೊಮೇಟೊ – ಜೇಡ ಹುಳು",
}
DISEASE_NAMES_EN = {
    "Tomato__Tomato_YellowLeaf__Curl_Virus":  "Tomato Yellow Leaf Curl Virus",
    "Tomato__Tomato_mosaic_virus":             "Tomato Mosaic Virus",
    "Tomato__Target_Spot":                     "Tomato Target Spot",
}
DISEASE_TYPES_KN = {
    "Fungal": "ಶಿಲೀಂಧ್ರ", "Bacterial": "ಬ್ಯಾಕ್ಟೀರಿಯಲ್",
    "Viral": "ವೈರಲ್", "Pest": "ಕೀಟ", "Healthy": "ಆರೋಗ್ಯಕರ",
}

# ══════════════════════════════════════════════════════════════════════════════
# CSS
# ══════════════════════════════════════════════════════════════════════════════
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600;700&family=Jost:wght@300;400;500;600&display=swap');

html, body, [class*="css"] { font-family: 'Jost', sans-serif; letter-spacing: 0.01em; }
h1, h2, h3 { font-family: 'Cormorant Garamond', serif !important; }

/* Radio button label text */
div[data-testid="stRadio"] label p {
    color: #d4b870 !important;
    font-size: 0.95rem !important;
}

.stApp {
    background-color: #12110f;
    background-image:
        radial-gradient(ellipse at 20% 10%, rgba(180,140,80,0.07) 0%, transparent 55%),
        radial-gradient(ellipse at 80% 85%, rgba(90,140,100,0.06) 0%, transparent 50%);
    color: #e8e0d0;
}
.hero {
    background: linear-gradient(135deg, #1c1a16 0%, #242018 60%, #1a1c14 100%);
    border-radius: 18px; padding: 2.4rem 3rem; margin-bottom: 2rem;
    border: 1px solid rgba(180,150,80,0.25);
    box-shadow: 0 4px 40px rgba(0,0,0,0.5), inset 0 1px 0 rgba(200,170,90,0.1);
    position: relative; overflow: hidden;
}
.hero::before {
    content: ''; position: absolute; top: 0; left: 0; right: 0; height: 1px;
    background: linear-gradient(90deg, transparent, rgba(200,170,90,0.4), transparent);
}
.hero h1 {
    font-size: 2.9rem; font-weight: 700; color: #d4b870;
    margin: 0 0 0.3rem 0; letter-spacing: -0.5px;
    font-family: 'Cormorant Garamond', serif !important;
}
.hero p { color: #9a9080; font-size: 1rem; margin: 0; font-weight: 300; }

.card {
    background: rgba(255,255,255,0.03); border: 1px solid rgba(180,150,80,0.14);
    border-radius: 14px; padding: 1.3rem 1.5rem; margin-bottom: 1.1rem;
    backdrop-filter: blur(8px); box-shadow: 0 2px 16px rgba(0,0,0,0.25);
    transition: border-color 0.2s;
}
.card:hover { border-color: rgba(180,150,80,0.28); }
.card-title {
    font-family: 'Jost', sans-serif; font-weight: 500; font-size: 0.68rem;
    letter-spacing: 3px; text-transform: uppercase; color: #b89a50; margin-bottom: 0.55rem;
}
.card-value { font-size: 1.45rem; font-weight: 500; color: #e8d9b0; }

iframe { display: none !important; }
div[data-testid="stCustomComponentV1"] { display: none !important; }           

.badge-safe {
    display:inline-block; background:linear-gradient(90deg,#1a3320,#1e4228);
    color:#7ecf94; border:1px solid rgba(100,190,120,0.3); border-radius:6px;
    padding:0.3rem 1rem; font-size:0.8rem; font-weight:600; letter-spacing:1.5px;
}
.badge-warn {
    display:inline-block; background:linear-gradient(90deg,#2e1a0e,#3d2010);
    color:#e8a060; border:1px solid rgba(220,130,60,0.3); border-radius:6px;
    padding:0.3rem 1rem; font-size:0.8rem; font-weight:600; letter-spacing:1.5px;
}
.badge-healthy {
    display:inline-block; background:linear-gradient(90deg,#142a1c,#1a3824);
    color:#80c896; border:1px solid rgba(100,185,120,0.3); border-radius:6px;
    padding:0.3rem 1rem; font-size:0.8rem; font-weight:600; letter-spacing:1.5px;
}
.badge-type {
    display:inline-block; background:rgba(180,150,80,0.08); border:1px solid rgba(180,150,80,0.22);
    color:#c8a860; border-radius:5px; padding:0.18rem 0.65rem; font-size:0.74rem;
    font-weight:500; letter-spacing:0.5px;
}
.pill {
    display:inline-block; background:rgba(180,150,80,0.07); border:1px solid rgba(180,150,80,0.2);
    color:#d4b870; border-radius:6px; padding:0.28rem 0.85rem; margin:0.18rem;
    font-size:0.82rem; font-weight:400; transition:background 0.2s;
}
.pill:hover { background:rgba(180,150,80,0.14); }

.dealer-card {
    background:rgba(255,255,255,0.025); border:1px solid rgba(180,150,80,0.12);
    border-radius:12px; padding:1rem 1.2rem; margin-bottom:0.8rem;
    transition:border-color 0.2s, transform 0.2s;
}
.dealer-card:hover { border-color:rgba(180,150,80,0.28); transform:translateY(-1px); }
.dealer-name { font-family:'Cormorant Garamond',serif; font-weight:600; font-size:1.05rem; color:#e0d0a8; }
.dealer-meta { font-size:0.8rem; color:#7a7060; margin-top:0.25rem; line-height:1.7; }

.voice-card {
    background:linear-gradient(120deg,rgba(180,150,80,0.06),rgba(100,150,100,0.04));
    border:1px solid rgba(180,150,80,0.2); border-radius:14px; padding:1.2rem 1.6rem; margin:1rem 0;
}
section[data-testid="stFileUploadDropzone"] {
    background:rgba(180,150,80,0.04) !important;
    border:1.5px dashed rgba(180,150,80,0.3) !important; border-radius:14px !important;
}
.stButton > button {
    background:linear-gradient(135deg,#2a2318,#332b1a); color:#d4b870;
    border:1px solid rgba(180,150,80,0.35); border-radius:8px;
    font-family:'Jost',sans-serif; font-weight:500; font-size:0.9rem;
    padding:0.55rem 1.8rem; letter-spacing:1px; transition:all 0.25s;
}
.stButton > button:hover {
    background:linear-gradient(135deg,#332b1a,#3d3320); border-color:rgba(180,150,80,0.6);
    color:#e8cc80; transform:translateY(-1px); box-shadow:0 4px 20px rgba(180,150,80,0.15);
}
hr { border-color:rgba(180,150,80,0.1) !important; }
.stTabs [data-baseweb="tab-list"] { background:transparent; gap:4px; }
.stTabs [data-baseweb="tab"] {
    background:rgba(180,150,80,0.06); border:1px solid rgba(180,150,80,0.15);
    border-radius:6px; color:#9a8860; font-family:'Jost',sans-serif;
    font-size:0.82rem; padding:0.3rem 0.9rem;
}
.stTabs [aria-selected="true"] {
    background:rgba(180,150,80,0.15) !important; border-color:rgba(180,150,80,0.4) !important;
    color:#d4b870 !important;
}
#MainMenu, footer { visibility: hidden; }
</style>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# HELPERS
# ══════════════════════════════════════════════════════════════════════════════
def T(key):
    lang = st.session_state.get("lang", "en")
    return TRANSLATIONS[lang].get(key, TRANSLATIONS["en"].get(key, key))

def disease_display_name(key):
    if st.session_state.get("lang") == "kn":
        return DISEASE_NAMES_KN.get(key, key.replace("_", " ").replace("  ", " ").strip())
    return DISEASE_NAMES_EN.get(key, __import__('re').sub(r'_+', ' ', key).strip())

def disease_type_display(dtype):
    if st.session_state.get("lang") == "kn":
        return DISEASE_TYPES_KN.get(dtype, dtype)
    return dtype

def disease_display_name_lang(key, lang):
    if lang == "kn":
        return DISEASE_NAMES_KN.get(key, key.replace("_", " ").strip())
    return DISEASE_NAMES_EN.get(key, __import__('re').sub(r'_+', ' ', key).strip())

def speak_gtts(text, lang_code):
    import base64, os, tempfile
    try:
        from gtts import gTTS
        gtts_lang = "kn" if lang_code.startswith("kn") else "en"
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as f:
            tmp_path = f.name
        gTTS(text=text, lang=gtts_lang, slow=False).save(tmp_path)
        with open(tmp_path, "rb") as f:
            b64 = base64.b64encode(f.read()).decode()
        os.unlink(tmp_path)
        st.components.v1.html(
            f'<audio autoplay style="display:none">'
            f'<source src="data:audio/mp3;base64,{b64}" type="audio/mp3"></audio>',
            height=0
        )
    except ImportError:
        st.error("gTTS not installed. Run: pip install gTTS")

def build_voice_summary(disease, info, weather_data):
    lang = st.session_state.get("lang", "en")
    t    = TRANSLATIONS[lang]
    parts = []
    dname      = disease_display_name(disease)
    is_healthy = info.get("type") == "Healthy"

    if is_healthy:
        parts.append(f"{t['voice_label_disease']}: {dname}.")
        parts.append(t["voice_label_healthy"])
    else:
        parts.append(f"{t['voice_label_disease']}: {dname}.")
        treats = info.get("treatment_kn" if lang == "kn" else "treatment", [])
        if treats and treats[0] not in ["No treatment needed", "ಚಿಕಿತ್ಸೆ ಅಗತ್ಯವಿಲ್ಲ"]:
            parts.append(f"{t['voice_label_treatment']}: {', '.join(treats)}.")
        if weather_data:
            from spray_advisor import check_conditions
            from spray_time    import find_best_spray_time
            status, _ = check_conditions(info, weather_data)
            spray_label = t["safe_to_spray"] if status == "SAFE TO SPRAY" else t["not_recommended"]
            spray_clean = spray_label.replace("✅","").replace("🚫","").strip()
            parts.append(f"{t['voice_label_spray']}: {spray_clean}.")
            bt = find_best_spray_time(weather_data, info, lang=lang)
            if bt:
                parts.append(f"{t['voice_label_window']}: {bt}.")
        if st.session_state.get("price_avg"):
            avg  = round(st.session_state["price_avg"], 2)
            cost = round(avg * 0.8, 2)
            parts.append(f"{t['voice_label_price']}: {avg} rupees.")
            parts.append(f"{t['voice_label_cost']}: {cost} rupees.")

    return " ".join(parts)


# ══════════════════════════════════════════════════════════════════════════════
# PAGE 1 – LANGUAGE SELECTION
# ══════════════════════════════════════════════════════════════════════════════
if "lang" not in st.session_state:
    st.markdown("""
    <div style="display:flex;flex-direction:column;align-items:center;
                justify-content:center;min-height:60vh;text-align:center;padding-top:3rem;">
      <div style="font-size:5rem;margin-bottom:1rem;">🌿</div>
      <div style="font-family:'Syne',sans-serif;font-size:3rem;font-weight:800;
                  color:#d4b870;letter-spacing:-1px;margin-bottom:0.4rem;">
        Kisan AI &nbsp;/&nbsp; ಕಿಸಾನ್ AI
      </div>
      <div style="color:#9a8060;font-size:1.1rem;margin-bottom:2.5rem;">
        Choose your language &nbsp;|&nbsp; ನಿಮ್ಮ ಭಾಷೆ ಆಯ್ಕೆ ಮಾಡಿ
      </div>
    </div>
    """, unsafe_allow_html=True)
    _, mid, _ = st.columns([1, 2, 1])
    with mid:
        chosen = st.radio(
            "lang_select",
            options=["en", "kn"],
            format_func=lambda x: "🇬🇧  English" if x == "en" else "🇮🇳  ಕನ್ನಡ (Kannada)",
            horizontal=True,
            label_visibility="collapsed",
        )
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("Continue / ಮುಂದುವರಿಯಿರಿ  →", use_container_width=True):
            st.session_state["lang"] = chosen
            st.rerun()
    st.stop()


# ══════════════════════════════════════════════════════════════════════════════
# PAGE 2 – MAIN APP
# ══════════════════════════════════════════════════════════════════════════════
hero_col, switch_col = st.columns([5, 1])
with hero_col:
    st.markdown(f"""
    <div class="hero">
      <h1>🌿 {T("app_title")}</h1>
      <p>{T("app_subtitle")}</p>
    </div>""", unsafe_allow_html=True)
with switch_col:
    st.markdown("<br><br>", unsafe_allow_html=True)
    if st.button(T("switch_lang")):
        st.session_state["lang"] = "kn" if st.session_state["lang"] == "en" else "en"
        st.rerun()

# ══════════════════════════════════════════════════════════════════════════════
# STEP 1 – Location & Weather
# ══════════════════════════════════════════════════════════════════════════════
st.markdown(f"### {T('section_location')}")
loc_col, weather_col = st.columns([1, 2])

with loc_col:
    prev_method = st.session_state.get("prev_loc_method")
    loc_method = st.radio(
        "loc_method",
        [T("auto_detect"), T("enter_manually")],
        horizontal=True, label_visibility="collapsed"
    )

    # Reset geo flag whenever user switches between modes
    if loc_method != prev_method:
        st.session_state["prev_loc_method"] = loc_method
        st.session_state["start_geo"] = False
        # Also clear location data so auto-detect runs fresh
        if loc_method == T("auto_detect"):
            for k in ["city", "lat", "lon", "weather"]:
                st.session_state.pop(k, None)

    if loc_method == T("enter_manually"):
        st.session_state.pop("start_geo", None)

    # ── AUTO-DETECT ───────────────────────────────────────────────────────
    if loc_method == T("auto_detect"):
        if "city" in st.session_state and "lat" in st.session_state:
            st.success(f"📌 {st.session_state['city']}")
            # Allow re-detection
            if st.button("🔄 Re-detect", key="btn_redetect"):
                for k in ["city", "lat", "lon", "weather", "start_geo"]:
                    st.session_state.pop(k, None)
                st.rerun()
        else:
            if st.button("🔍 " + T("auto_detect"), key="btn_auto_detect"):
                st.session_state["start_geo"] = True

            if st.session_state.get("start_geo"):
                from streamlit_js_eval import get_geolocation
                st.caption(T("location_permission"))
                loc = get_geolocation()
                if loc:
                    lat = loc["coords"]["latitude"]
                    lon = loc["coords"]["longitude"]
                    with st.spinner(T("detecting")):
                        try:
                            import requests
                            rev = requests.get(
                                "https://nominatim.openstreetmap.org/reverse",
                                params={"lat": lat, "lon": lon, "format": "json"},
                                headers={"User-Agent": "KisanAI/1.0"}
                            ).json()
                            city = (
                                rev.get("address", {}).get("city") or
                                rev.get("address", {}).get("town") or
                                rev.get("address", {}).get("village") or
                                "Your Location"
                            )
                            from location_weather import get_weather
                            weather = get_weather(lat, lon)
                            st.session_state["city"]    = city
                            st.session_state["lat"]     = lat
                            st.session_state["lon"]     = lon
                            st.session_state["weather"] = weather
                            st.session_state["start_geo"] = False
                            st.rerun()
                        except Exception as e:
                            st.error(f"{T('weather_error')}: {e}")

    # ── MANUAL ENTRY ──────────────────────────────────────────────────────
    else:
        manual_city = st.text_input(
            T("enter_city"), placeholder=T("city_placeholder"),
            label_visibility="collapsed"
        )
        if st.button(T("btn_get_weather")):
            if manual_city.strip():
                with st.spinner(f"{T('fetching_weather')} {manual_city}..."):
                    try:
                        import requests
                        geo = requests.get(
                            "https://geocoding-api.open-meteo.com/v1/search",
                            params={"name": manual_city, "count": 1,
                                    "language": "en", "format": "json"}
                        ).json()
                        results = geo.get("results", [])
                        if not results:
                            st.error(T("city_not_found"))
                        else:
                            r = results[0]
                            lat, lon = r["latitude"], r["longitude"]
                            city = r.get("name", manual_city)
                            from location_weather import get_weather
                            weather = get_weather(lat, lon)
                            st.session_state["city"]    = city
                            st.session_state["lat"]     = lat
                            st.session_state["lon"]     = lon
                            st.session_state["weather"] = weather
                            st.success(f"📌 {city}")
                    except Exception as e:
                        st.error(f"{T('weather_error')}: {e}")
            else:
                st.warning(T("enter_city_warning"))

with weather_col:
    if "weather" in st.session_state:
        w = st.session_state["weather"]
        wc1, wc2, wc3 = st.columns(3)
        wc1.markdown(f'<div class="card"><div class="card-title">{T("temperature")}</div>'
                     f'<div class="card-value">{w["temp"]} °C</div></div>', unsafe_allow_html=True)
        wc2.markdown(f'<div class="card"><div class="card-title">{T("wind_speed")}</div>'
                     f'<div class="card-value">{w["wind"]} km/h</div></div>', unsafe_allow_html=True)
        wc3.markdown(f'<div class="card"><div class="card-title">{T("city_label")}</div>'
                     f'<div class="card-value" style="font-size:1.1rem">'
                     f'{st.session_state.get("city","—")}</div></div>', unsafe_allow_html=True)

st.divider()

# ══════════════════════════════════════════════════════════════════════════════
# STEP 2 – Upload Leaf Image
# ══════════════════════════════════════════════════════════════════════════════
st.markdown(f"### {T('section_leaf')}")

uploaded = st.file_uploader(
    T("upload_prompt"), type=["jpg", "jpeg", "png"],
    label_visibility="collapsed"
)

if uploaded:
    img_col, result_col = st.columns([1, 1])

    with img_col:
        img = Image.open(uploaded).convert("RGB")
        st.image(img, caption=T("upload_prompt"), use_container_width=True)

    with result_col:
        with st.spinner(T("analysing")):
            try:
                device     = torch.device("cuda" if torch.cuda.is_available() else "cpu")
                checkpoint = torch.load("vit_best.pth", map_location=device)
                model      = timm.create_model(
                    'vit_base_patch16_224', pretrained=False,
                    num_classes=checkpoint["num_classes"]
                )
                model.load_state_dict(checkpoint["model_state_dict"])
                model.to(device)
                model.eval()
                class_names = checkpoint["class_names"]
                tf = transforms.Compose([transforms.Resize((224, 224)), transforms.ToTensor()])
                with torch.no_grad():
                    out = model(tf(img).unsqueeze(0).to(device))
                pred    = out.argmax(1).item()
                disease = class_names[pred]
                st.session_state["disease"] = disease
            except Exception as e:
                st.error(f"{T('model_error')}: {e}")

        if "disease" in st.session_state:
            from disease_info import disease_info as _di
            disease      = st.session_state["disease"]
            info         = _di.get(disease, {})
            disease_type = info.get("type", "Unknown")
            display_name = disease_display_name(disease)
            dtype_d      = disease_type_display(disease_type)
            is_healthy   = disease_type == "Healthy"
            badge = (f'<span class="badge-healthy">{T("healthy_badge")}</span>'
                     if is_healthy else
                     f'<span class="badge-warn">{T("disease_badge")}</span>')

            st.markdown(f"""
            <div class="card">
              <div class="card-title">{T("detected_condition")}</div>
              <div style="font-family:'Syne',sans-serif;font-size:1.25rem;font-weight:700;
                          color:#e8d9b0;margin-bottom:0.6rem;">{display_name}</div>
              {badge}{'&nbsp;<span class="badge-type">' + dtype_d + '</span>' if not is_healthy else ''}
            </div>""", unsafe_allow_html=True)

            if not is_healthy:
                _lang_now = st.session_state.get("lang", "en")
                treatments = info.get("treatment_kn" if _lang_now == "kn" else "treatment", [])
                pills = "".join(f'<span class="pill">💊 {tr}</span>' for tr in treatments)
                st.markdown(f"""
                <div class="card">
                  <div class="card-title">{T("recommended_treatment")}</div>
                  <div style="margin-top:0.4rem">{pills}</div>
                </div>""", unsafe_allow_html=True)

st.divider()

# ══════════════════════════════════════════════════════════════════════════════
# STEP 3 – Spray Advisory  (disease only)
# ══════════════════════════════════════════════════════════════════════════════
from disease_info import disease_info as _di_check
_is_healthy = _di_check.get(st.session_state.get("disease", ""), {}).get("type") == "Healthy"

if "disease" in st.session_state and "weather" in st.session_state and not _is_healthy:
    from disease_info import disease_info as _di
    from spray_advisor import check_conditions
    from spray_time    import find_best_spray_time

    _disease = st.session_state["disease"]
    _weather = st.session_state["weather"]
    _info    = _di.get(_disease, {})

    st.markdown(f"### {T('section_spray')}")
    adv_col, time_col = st.columns(2)

    status, reason = check_conditions(_info, _weather)
    best_time      = find_best_spray_time(_weather, _info, lang=st.session_state.get("lang", "en"))

    with adv_col:
        if status == "SAFE TO SPRAY":
            st.markdown(f"""
            <div class="card"><div class="card-title">{T("advisory_status")}</div>
              <span class="badge-safe">{T("safe_to_spray")}</span>
              <p style="color:#9a8060;margin-top:0.6rem;font-size:0.9rem;">{reason}</p>
            </div>""", unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="card"><div class="card-title">{T("advisory_status")}</div>
              <span class="badge-warn">{T("not_recommended")}</span>
              <p style="color:#c8904a;margin-top:0.6rem;font-size:0.9rem;">{reason}</p>
            </div>""", unsafe_allow_html=True)

    with time_col:
        if best_time:
            st.markdown(f"""
            <div class="card"><div class="card-title">{T("best_spray_window")}</div>
              <div class="card-value">🕐 {best_time}</div>
            </div>""", unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="card"><div class="card-title">{T("best_spray_window")}</div>
              <div style="color:#c8904a">{T("no_window")}</div>
            </div>""", unsafe_allow_html=True)

    st.divider()

    # ══════════════════════════════════════════════════════════════════════════
    # STEP 4 – Market Prices
    # ══════════════════════════════════════════════════════════════════════════
    st.markdown(f"### {T('section_price')}")

    if st.button(T("btn_fetch_prices")):
        _info2     = _di.get(st.session_state["disease"], {})
        treatments = _info2.get("treatment", [])
        city       = st.session_state.get("city", "Bengaluru")

        NON_CHEMICAL = {
            "No treatment needed",
            "Remove infected plants",
            "Control aphid vectors",
            "Control whitefly with Imidacloprid",
        }
        chemical_treatments = [t for t in treatments if t not in NON_CHEMICAL]

        if chemical_treatments:
            all_prices = {}
            for chemical in chemical_treatments:
                with st.spinner(f"{T('searching_prices')} {chemical}..."):
                    try:
                        from medicine_price import get_medicine_price
                        avg_price, df = get_medicine_price(chemical, city)
                        all_prices[chemical] = (avg_price, df)
                    except Exception as e:
                        st.error(f"{T('price_error')} ({chemical}): {e}")
            st.session_state["price_all"] = all_prices
            first = chemical_treatments[0]
            if first in all_prices:
                st.session_state["price_avg"] = all_prices[first][0]
        else:
            st.info(T("no_treatment_needed"))

    if "price_all" in st.session_state:
        all_prices = st.session_state["price_all"]
        if all_prices:
            tabs = st.tabs(list(all_prices.keys()))
            for tab, (chemical, (avg_price, df)) in zip(tabs, all_prices.items()):
                with tab:
                    if avg_price:
                        cost_per_acre = round(avg_price * 0.8, 2)
                        pc1, pc2 = st.columns(2)
                        pc1.markdown(
                            f'<div class="card"><div class="card-title">{T("avg_price")}</div>'
                            f'<div class="card-value">₹ {round(avg_price, 2)}</div></div>',
                            unsafe_allow_html=True)
                        pc2.markdown(
                            f'<div class="card"><div class="card-title">{T("cost_per_acre")}</div>'
                            f'<div class="card-value">₹ {cost_per_acre}</div></div>',
                            unsafe_allow_html=True)

                    st.markdown(f"**{T('online_products')}**")
                    rows_html = ""
                    for _, row in df.iterrows():
                        name  = row.get("Product Name") or "—"
                        price = row.get("Price (₹)")
                        vend  = row.get("Vendor") or "—"
                        link  = row.get("Link")
                        ps    = f"₹ {price:,.0f}" if price and str(price) != "nan" else "N/A"
                        nc    = (f'<a href="{link}" target="_blank" style="color:#b89a50;text-decoration:none;">'
                                 f'{name} ↗</a>'
                                 if link and str(link) != "nan" else name)
                        rows_html += (
                            f'<tr>'
                            f'<td style="padding:0.55rem 0.8rem;border-bottom:1px solid rgba(100,200,120,0.1);">{nc}</td>'
                            f'<td style="padding:0.55rem 0.8rem;border-bottom:1px solid rgba(100,200,120,0.1);'
                            f'color:#d4b870;font-weight:600;white-space:nowrap;">{ps}</td>'
                            f'<td style="padding:0.55rem 0.8rem;border-bottom:1px solid rgba(100,200,120,0.1);'
                            f'color:#9a8060;">{vend}</td></tr>')

                    th = lambda k: (
                        f'<th style="padding:0.6rem 0.8rem;text-align:left;color:#b89a50;'
                        f'font-family:Syne,sans-serif;letter-spacing:1px;font-size:0.72rem;'
                        f'text-transform:uppercase;">{T(k)}</th>')
                    st.markdown(
                        f'<div style="overflow-x:auto;border-radius:12px;'
                        f'border:1px solid rgba(180,150,80,0.14);background:rgba(255,255,255,0.02);">'
                        f'<table style="width:100%;border-collapse:collapse;'
                        f'font-family:DM Sans,sans-serif;font-size:0.83rem;color:#e8f5e2;">'
                        f'<thead><tr style="background:rgba(180,150,80,0.1);">'
                        f'{th("product_col")}{th("price_col")}{th("vendor_col")}'
                        f'</tr></thead><tbody>{rows_html}</tbody></table></div>',
                        unsafe_allow_html=True)

    st.divider()

    # ══════════════════════════════════════════════════════════════════════════
    # STEP 5 – Nearest Dealers
    # ══════════════════════════════════════════════════════════════════════════
    st.markdown(f"### {T('section_dealers')}")

    if "lat" in st.session_state and "lon" in st.session_state:
        if st.button(T("btn_find_dealers")):
            with st.spinner(T("locating")):
                try:
                    from dealers import get_dealers
                    st.session_state["dealers"] = get_dealers(
                        st.session_state["lat"], st.session_state["lon"]
                    )
                except Exception as e:
                    st.error(f"{T('dealer_error')}: {e}")

        if "dealers" in st.session_state:
            dealers = st.session_state["dealers"]
            if dealers:
                cols = st.columns(min(len(dealers), 3))
                for i, d in enumerate(dealers):
                    with cols[i % 3]:
                        st.markdown(f"""
                        <div class="dealer-card">
                          <div class="dealer-name">🏬 {d['name']}</div>
                          <div class="dealer-meta">
                            📍 {d['area']}, {d['district']}<br>
                            📏 {d['distance']} {T("km_away")}
                          </div>
                          <a href="{d['map']}" target="_blank"
                             style="color:#b89a50;font-size:0.8rem;text-decoration:none;">
                            {T("open_maps")}
                          </a>
                        </div>""", unsafe_allow_html=True)
            else:
                st.info(T("no_dealers"))
    else:
        st.info(T("detect_first"))

    st.divider()

# ══════════════════════════════════════════════════════════════════════════════
# WRITTEN SUMMARY
# ══════════════════════════════════════════════════════════════════════════════
if "disease" in st.session_state:
    from disease_info import disease_info as _di_s
    _disease_s    = st.session_state["disease"]
    _info_s       = _di_s.get(_disease_s, {})
    _is_healthy_s = _info_s.get("type") == "Healthy"
    _weather_s    = st.session_state.get("weather")
    _lang         = st.session_state.get("lang", "en")

    dname = disease_display_name(_disease_s)

    treatments   = _info_s.get("treatment_kn" if _lang == "kn" else "treatment", [])
    treat_str    = ", ".join(treatments) if treatments and treatments[0] not in ["No treatment needed", "ಚಿಕಿತ್ಸೆ ಅಗತ್ಯವಿಲ್ಲ"] else ("No treatment needed" if _lang == "en" else "ಚಿಕಿತ್ಸೆ ಅಗತ್ಯವಿಲ್ಲ")

    spray_status = window_str = None
    if _weather_s and not _is_healthy_s:
        from spray_advisor import check_conditions
        from spray_time    import find_best_spray_time
        status_s, _ = check_conditions(_info_s, _weather_s)
        spray_status = status_s
        window_str   = find_best_spray_time(_weather_s, _info_s, lang=_lang)

    avg_price_s = st.session_state.get("price_avg")
    city        = st.session_state.get("city", "")

    # ── Build paragraph ──────────────────────────────────────────────────
    if _lang == "en":
        if _is_healthy_s:
            para = (
                f"The uploaded leaf has been analysed and the plant appears to be <strong>healthy</strong> "
                f"— no disease was detected. No chemical treatment is required at this time. "
                f"Continue regular monitoring and maintain good field hygiene to keep your crop in good condition."
            )
        else:
            para = f"The uploaded leaf has been analysed and <strong>{dname}</strong> has been detected. "
            if treat_str and treat_str != "No treatment needed":
                para += f"The recommended treatment includes <strong>{treat_str}</strong>. "
            if spray_status:
                if spray_status == "SAFE TO SPRAY":
                    para += f"Current weather conditions in <strong>{city}</strong> are suitable for spraying. "
                else:
                    para += f"Current weather conditions in <strong>{city}</strong> are not ideal for spraying — consider waiting for better conditions. "
            if window_str:
                para += f"The best spray window is <strong>{window_str}</strong>. "
            if avg_price_s:
                cost = round(avg_price_s * 0.8, 2)
                para += (
                    f"The average market price for the recommended medicine is "
                    f"<strong>₹ {round(avg_price_s, 2)}</strong>, "
                    f"with an estimated cost of <strong>₹ {cost}</strong> per acre."
                )

    else:  # Kannada
        if _is_healthy_s:
            para = (
                f"ಅಪ್‌ಲೋಡ್ ಮಾಡಿದ ಎಲೆಯನ್ನು ವಿಶ್ಲೇಷಿಸಲಾಗಿದೆ ಮತ್ತು ಗಿಡವು <strong>ಆರೋಗ್ಯಕರ</strong>ವಾಗಿದೆ "
                f"— ಯಾವುದೇ ರೋಗ ಪತ್ತೆಯಾಗಿಲ್ಲ. ಈ ಸಮಯದಲ್ಲಿ ರಾಸಾಯನಿಕ ಚಿಕಿತ್ಸೆ ಅಗತ್ಯವಿಲ್ಲ. "
                f"ನಿಯಮಿತ ಮೇಲ್ವಿಚಾರಣೆ ಮುಂದುವರಿಸಿ ಮತ್ತು ಉತ್ತಮ ಕ್ಷೇತ್ರ ನೈರ್ಮಲ್ಯ ಕಾಪಾಡಿ."
            )
        else:
            para = f"ಅಪ್‌ಲೋಡ್ ಮಾಡಿದ ಎಲೆಯನ್ನು ವಿಶ್ಲೇಷಿಸಲಾಗಿದೆ ಮತ್ತು <strong>{dname}</strong> ರೋಗ ಪತ್ತೆಯಾಗಿದೆ. "
            if treat_str and treat_str != "ಚಿಕಿತ್ಸೆ ಅಗತ್ಯವಿಲ್ಲ":
                para += f"ಶಿಫಾರಸು ಮಾಡಿದ ಚಿಕಿತ್ಸೆ: <strong>{treat_str}</strong>. "
            if spray_status:
                if spray_status == "SAFE TO SPRAY":
                    para += f"<strong>{city}</strong>ನಲ್ಲಿ ಪ್ರಸ್ತುತ ಹವಾಮಾನ ಸ್ಥಿತಿಗಳು ಸ್ಪ್ರೇ ಮಾಡಲು ಸೂಕ್ತವಾಗಿವೆ. "
                else:
                    para += f"<strong>{city}</strong>ನಲ್ಲಿ ಪ್ರಸ್ತುತ ಹವಾಮಾನ ಸ್ಪ್ರೇಗೆ ಅನುಕೂಲಕರವಾಗಿಲ್ಲ — ಉತ್ತಮ ಸಮಯಕ್ಕಾಗಿ ಕಾಯಿರಿ. "
            if window_str:
                para += f"ಅತ್ಯುತ್ತಮ ಸ್ಪ್ರೇ ಸಮಯ <strong>{window_str}</strong>. "
            if avg_price_s:
                cost = round(avg_price_s * 0.8, 2)
                para += (
                    f"ಶಿಫಾರಸು ಮಾಡಿದ ಔಷಧದ ಸರಾಸರಿ ಮಾರುಕಟ್ಟೆ ಬೆಲೆ "
                    f"<strong>₹ {round(avg_price_s, 2)}</strong> ಆಗಿದ್ದು, "
                    f"ಪ್ರತಿ ಎಕರೆಗೆ ಅಂದಾಜು ವೆಚ್ಚ <strong>₹ {cost}</strong> ಆಗಿದೆ."
                )

    heading = "📋 Summary" if _lang == "en" else "📋 ಸಾರಾಂಶ"

    st.markdown(f"""
    <div class="card" style="margin-top:1.5rem;">
      <div class="card-title" style="font-size:0.72rem;letter-spacing:3px;margin-bottom:0.9rem;">
        {heading}
      </div>
      <p style="color:#c8d4f0;font-size:0.97rem;line-height:1.85;margin:0;">
        {para}
      </p>
    </div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# VOICE SUMMARY — always at the bottom, only shown after a leaf is analysed
# ══════════════════════════════════════════════════════════════════════════════
if "disease" in st.session_state:
    st.markdown(f"""
    <div class="voice-card">
      <div style="font-family:'Syne',sans-serif;font-weight:700;font-size:1.05rem;
                  color:#d4b870;margin-bottom:0.3rem;">🔊 {T("btn_voice")}</div>
      <div style="font-size:0.82rem;color:#9a8060;">{T("voice_intro")}</div>
    </div>""", unsafe_allow_html=True)

    if st.button(T("btn_voice"), key="voice_bottom"):
        from disease_info import disease_info as _di_v
        _disease_v = st.session_state["disease"]
        _info_v    = _di_v.get(_disease_v, {})
        _weather_v = st.session_state.get("weather")
        summary    = build_voice_summary(_disease_v, _info_v, _weather_v)
        with st.spinner(T("voice_speaking")):
            speak_gtts(summary, T("voice_lang_code"))
        st.success(T("voice_speaking"))

# ── footer ─────────────────────────────────────────────────────────────────────
st.markdown(f"""
<div style="text-align:center;margin-top:3rem;color:#6a5a38;font-size:0.78rem;
            font-family:'DM Sans',sans-serif;letter-spacing:1px;">
  {T("footer")}
</div>""", unsafe_allow_html=True)