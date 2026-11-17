# 🌿 Kisan AI — Crop Disease Detection & Smart Spray Advisory

A bilingual (English / ಕನ್ನಡ) web app that helps Indian farmers diagnose crop diseases from a leaf photo and decide **what** to spray and **when**.

Upload a leaf image and Kisan AI will:

1. Identify the disease using a fine-tuned **Vision Transformer (ViT-B/16)**
2. Recommend treatments for that disease
3. Check live local weather and say whether it is safe to spray
4. Suggest the best spray window (morning / evening) from the hourly forecast
5. Estimate medicine prices and cost per acre
6. List nearby fertilizer dealers (Karnataka dataset)
7. Read a summary aloud in English or Kannada

---

## Demo

<!-- Add screenshots here after uploading them to the repo, e.g.
![Home](screenshots/home.png)
![Result](screenshots/result.png)
-->

---

## Model

| Item | Detail |
|---|---|
| Architecture | ViT-B/16 (`vit_base_patch16_224`, via `timm`) |
| Pretrained on | ImageNet |
| Dataset | PlantVillage (Tomato, Potato, Pepper) |
| Images / classes | 20,638 images, 15 classes |
| Split | 70 / 15 / 15 (train / val / test), stratified |
| Training | 20 epochs on a free Colab T4 |
| Phase 1 (epochs 1–5) | Classification head only |
| Phase 2 (epochs 6–20) | Last 2 transformer blocks + head |
| Loss / optimizer | CrossEntropy (label smoothing 0.1) / AdamW |
| Test accuracy | **_fill in after training_** |

**Classes:** Pepper (bacterial spot, healthy) · Potato (early blight, late blight, healthy) · Tomato (bacterial spot, early blight, late blight, leaf mold, Septoria leaf spot, spider mites, target spot, mosaic virus, yellow leaf curl virus, healthy)

---

## Project structure

```
Kisan_AI/
├── app.py                  # Streamlit app (UI, bilingual text, session state)
├── disease_info.py         # Disease → treatments (EN + KN) and spray thresholds
├── spray_advisor.py        # Current weather vs. thresholds → safe / not safe
├── spray_time.py           # Best spray window from hourly forecast
├── location_weather.py     # Weather fetch (Open-Meteo)
├── medicine_price.py       # Medicine price lookup
├── dealers.py              # Nearest dealer lookup
├── karnataka_dealers_*.csv # Dealer data
├── disease_model.py        # Model helper
├── model_train.py          # Training script (run on Colab)
├── resume_train.py         # Resume training after a Colab disconnect
├── requirements.txt
└── README.md
```

---

## Setup

### 1. Clone and install

```bash
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>

python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Mac / Linux

pip install -r requirements.txt
```

### 2. Get the model weights

The `.pth` files are about 330 MB each, which is over GitHub's 100 MB file limit, so they are **not in this repo**.

Download `vit_best.pth` from: **<add your Google Drive / Hugging Face link here>**

Place it in the project root, next to `app.py`.

### 3. Run

```bash
streamlit run app.py
```

Open `http://localhost:8501`.

---

## Training your own model

Training is designed for a free Google Colab T4 GPU.

1. Download PlantVillage and unzip it to `/content/PlantVillage`
2. Mount Google Drive so checkpoints survive a disconnect, and set in `model_train.py`:
   ```python
   "checkpoint_dir": "/content/drive/MyDrive/kisan_checkpoints",
   ```
3. Run `model_train.py`. It saves `vit_epoch_XX.pth` every epoch, plus `vit_best.pth` and `vit_full_checkpoint.pth`.
4. If Colab disconnects, run `resume_train.py`.
5. At the end it produces training curves, a confusion matrix, and a per-class accuracy chart.

Each checkpoint stores `model_state_dict`, `num_classes`, and `class_names`, which is all `app.py` needs to rebuild the model.

---

## APIs and services

| Service | Used for | Key needed |
|---|---|---|
| [Open-Meteo Forecast](https://open-meteo.com/) | Current + hourly weather | No |
| Open-Meteo Geocoding | City name → coordinates | No |
| [OpenStreetMap Nominatim](https://nominatim.org/) | Coordinates → city name | No |
| Browser Geolocation (`streamlit-js-eval`) | Auto-detect GPS location | No |
| Google TTS (`gTTS`) | Voice summary in EN / KN | No |

---

## Limitations

- Trained on PlantVillage, which has clean, lab-style images. Accuracy on real field photos with cluttered backgrounds may be lower.
- Only 3 crops and 15 classes are supported.
- Spray advice is based on general thresholds and is **not a substitute for an agronomist**. Always follow the pesticide label.
- Needs an internet connection for weather, geocoding, prices, and voice. Only the disease prediction runs locally.
- Dealer data covers Karnataka only.

---

## Future work

- Train on field-condition images for better real-world accuracy
- Add more crops and diseases
- Grad-CAM heatmaps in the app to show what the model looked at
- Cache the model load for faster inference
- Optional LLM layer for conversational follow-up advice

---

## Acknowledgements

- [PlantVillage dataset](https://www.kaggle.com/datasets/emmarex/plantdisease)
- [timm](https://github.com/huggingface/pytorch-image-models) for the ViT implementation
- [Open-Meteo](https://open-meteo.com/) and [OpenStreetMap](https://www.openstreetmap.org/) for free APIs

## License

MIT. See [LICENSE](LICENSE).
