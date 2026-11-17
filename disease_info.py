disease_info = {

    # ── Pepper ────────────────────────────────────────────────────────────────
    "Pepper__bell___Bacterial_spot": {
        "type": "Bacterial",
        "treatment": ["Copper fungicide", "Streptomycin", "Mancozeb"],
        "treatment_kn": ["ಕಾಪರ್ ಫಂಗಿಸೈಡ್", "ಸ್ಟ್ರೆಪ್ಟೋಮೈಸಿನ್", "ಮ್ಯಾಂಕೋಜೆಬ್"],
        "spray_temp_min": 15, "spray_temp_max": 32,
        "spray_wind_max": 15, "spray_rh_min": 40, "spray_rh_max": 85,
    },
    "Pepper__bell___healthy": {
        "type": "Healthy",
        "treatment": ["No treatment needed"],
        "treatment_kn": ["ಚಿಕಿತ್ಸೆ ಅಗತ್ಯವಿಲ್ಲ"],
    },

    # ── Potato ────────────────────────────────────────────────────────────────
    "Potato___Early_blight": {
        "type": "Fungal",
        "treatment": ["Mancozeb", "Chlorothalonil", "Azoxystrobin"],
        "treatment_kn": ["ಮ್ಯಾಂಕೋಜೆಬ್", "ಕ್ಲೋರೋಥಾಲೋನಿಲ್", "ಅಜೋಕ್ಸಿಸ್ಟ್ರೋಬಿನ್"],
        "spray_temp_min": 15, "spray_temp_max": 32,
        "spray_wind_max": 15, "spray_rh_min": 40, "spray_rh_max": 85,
    },
    "Potato___Late_blight": {
        "type": "Fungal",
        "treatment": ["Metalaxyl + Mancozeb", "Propineb", "Cymoxanil"],
        "treatment_kn": ["ಮೆಟಲಾಕ್ಸಿಲ್ + ಮ್ಯಾಂಕೋಜೆಬ್", "ಪ್ರೊಪಿನೆಬ್", "ಸೈಮೊಕ್ಸಾನಿಲ್"],
        "spray_temp_min": 12, "spray_temp_max": 28,
        "spray_wind_max": 12, "spray_rh_min": 50, "spray_rh_max": 90,
    },
    "Potato___healthy": {
        "type": "Healthy",
        "treatment": ["No treatment needed"],
        "treatment_kn": ["ಚಿಕಿತ್ಸೆ ಅಗತ್ಯವಿಲ್ಲ"],
    },

    # ── Tomato ────────────────────────────────────────────────────────────────
    "Tomato__Target_Spot": {
        "type": "Fungal",
        "treatment": ["Azoxystrobin", "Difenoconazole", "Chlorothalonil"],
        "treatment_kn": ["ಅಜೋಕ್ಸಿಸ್ಟ್ರೋಬಿನ್", "ಡಿಫೆನೋಕೊನಜೋಲ್", "ಕ್ಲೋರೋಥಾಲೋನಿಲ್"],
        "spray_temp_min": 15, "spray_temp_max": 32,
        "spray_wind_max": 15, "spray_rh_min": 40, "spray_rh_max": 85,
    },
    "Tomato__Tomato_mosaic_virus": {
        "type": "Viral",
        "treatment": ["Remove infected plants", "Control aphid vectors", "Imidacloprid"],
        "treatment_kn": ["ಸೋಂಕಿತ ಗಿಡಗಳನ್ನು ತೆಗೆದುಹಾಕಿ", "ಗಿಡಹೇನು ನಿಯಂತ್ರಿಸಿ", "ಇಮಿಡಾಕ್ಲೋಪ್ರಿಡ್"],
        "spray_temp_min": 15, "spray_temp_max": 35,
        "spray_wind_max": 15, "spray_rh_min": 35, "spray_rh_max": 90,
    },
    "Tomato__Tomato_YellowLeaf__Curl_Virus": {
        "type": "Viral",
        "treatment": ["Remove infected plants", "Control whitefly with Imidacloprid", "Thiamethoxam"],
        "treatment_kn": ["ಸೋಂಕಿತ ಗಿಡಗಳನ್ನು ತೆಗೆದುಹಾಕಿ", "ಬಿಳಿನೊಣ ನಿಯಂತ್ರಣಕ್ಕೆ ಇಮಿಡಾಕ್ಲೋಪ್ರಿಡ್ ಬಳಸಿ", "ಥಯಾಮೆಥಾಕ್ಸಾಮ್"],
        "spray_temp_min": 15, "spray_temp_max": 35,
        "spray_wind_max": 15, "spray_rh_min": 35, "spray_rh_max": 90,
    },
    "Tomato_Bacterial_spot": {
        "type": "Bacterial",
        "treatment": ["Copper fungicide", "Streptomycin"],
        "treatment_kn": ["ಕಾಪರ್ ಫಂಗಿಸೈಡ್", "ಸ್ಟ್ರೆಪ್ಟೋಮೈಸಿನ್"],
        "spray_temp_min": 15, "spray_temp_max": 32,
        "spray_wind_max": 15, "spray_rh_min": 40, "spray_rh_max": 85,
    },
    "Tomato_Early_blight": {
        "type": "Fungal",
        "treatment": ["Mancozeb", "Difenoconazole", "Azoxystrobin"],
        "treatment_kn": ["ಮ್ಯಾಂಕೋಜೆಬ್", "ಡಿಫೆನೋಕೊನಜೋಲ್", "ಅಜೋಕ್ಸಿಸ್ಟ್ರೋಬಿನ್"],
        "spray_temp_min": 15, "spray_temp_max": 32,
        "spray_wind_max": 15, "spray_rh_min": 40, "spray_rh_max": 85,
    },
    "Tomato_healthy": {
        "type": "Healthy",
        "treatment": ["No treatment needed"],
        "treatment_kn": ["ಚಿಕಿತ್ಸೆ ಅಗತ್ಯವಿಲ್ಲ"],
    },
    "Tomato_Late_blight": {
        "type": "Fungal",
        "treatment": ["Metalaxyl + Mancozeb", "Propineb"],
        "treatment_kn": ["ಮೆಟಲಾಕ್ಸಿಲ್ + ಮ್ಯಾಂಕೋಜೆಬ್", "ಪ್ರೊಪಿನೆಬ್"],
        "spray_temp_min": 12, "spray_temp_max": 28,
        "spray_wind_max": 12, "spray_rh_min": 50, "spray_rh_max": 90,
    },
    "Tomato_Leaf_Mold": {
        "type": "Fungal",
        "treatment": ["Hexaconazole", "Azoxystrobin"],
        "treatment_kn": ["ಹೆಕ್ಸಾಕೊನಜೋಲ್", "ಅಜೋಕ್ಸಿಸ್ಟ್ರೋಬಿನ್"],
        "spray_temp_min": 15, "spray_temp_max": 30,
        "spray_wind_max": 15, "spray_rh_min": 55, "spray_rh_max": 90,
    },
    "Tomato_Septoria_leaf_spot": {
        "type": "Fungal",
        "treatment": ["Chlorothalonil", "Mancozeb"],
        "treatment_kn": ["ಕ್ಲೋರೋಥಾಲೋನಿಲ್", "ಮ್ಯಾಂಕೋಜೆಬ್"],
        "spray_temp_min": 15, "spray_temp_max": 32,
        "spray_wind_max": 15, "spray_rh_min": 40, "spray_rh_max": 85,
    },
    "Tomato_Spider_mites_Two_spotted_spider_mite": {
        "type": "Pest",
        "treatment": ["Abamectin", "Spiromesifen", "Propargite"],
        "treatment_kn": ["ಅಬಾಮೆಕ್ಟಿನ್", "ಸ್ಪೈರೋಮೆಸಿಫೆನ್", "ಪ್ರೊಪಾರ್ಗೈಟ್"],
        "spray_temp_min": 20, "spray_temp_max": 35,
        "spray_wind_max": 10, "spray_rh_min": 30, "spray_rh_max": 70,
    },
}