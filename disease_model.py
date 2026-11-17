import torch
import timm
from torchvision import transforms
from PIL import Image

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

checkpoint = torch.load("best_model_final.pth", map_location=device)

# Handle different checkpoint formats
if "num_classes" in checkpoint:
    num_classes = checkpoint["num_classes"]
elif "class_names" in checkpoint:
    num_classes = len(checkpoint["class_names"])
else:
    num_classes = 33  # fallback for your new 33-class model

model = timm.create_model(
    'vit_base_patch16_224',
    pretrained=False,
    num_classes=num_classes
)

# Handle different state_dict key formats
if "model_state_dict" in checkpoint:
    model.load_state_dict(checkpoint["model_state_dict"])
elif "state_dict" in checkpoint:
    model.load_state_dict(checkpoint["state_dict"])
else:
    model.load_state_dict(checkpoint)

model.to(device)
model.eval()

# Handle class_names
if "class_names" in checkpoint:
    class_names = checkpoint["class_names"]
else:
    # fallback order matching your 33 classes
    class_names = [
        "Corn_(maize)_Cercospora_leaf_spot_Gray_leaf_spot",
        "Corn_(maize)_Common_rust_",
        "Corn_(maize)_Northern_Leaf_Blight",
        "Corn_(maize)_healthy",
        "Grape_Black_rot",
        "Grape_Esca_(Black_Measles)",
        "Grape_Leaf_blight_(Isariopsis_Leaf_Spot)",
        "Grape_healthy",
        "Peach_Bacterial_spot",
        "Peach_healthy",
        "Pepper_bell_Bacterial_spot",
        "Pepper_bell_healthy",
        "Potato_Early_blight",
        "Potato_Late_blight",
        "Potato_healthy",
        "Tomato_Bacterial_spot",
        "Tomato_Early_blight",
        "Tomato_Late_blight",
        "Tomato_Leaf_Mold",
        "Tomato_Septoria_leaf_spot",
        "Tomato_Spider_mites_Two-spotted_spider_mite",
        "Tomato_Target_Spot",
        "Tomato_Yellow_Leaf_Curl_Virus",
        "Tomato_healthy",
        "Tomato_mosaic_virus",
        "banana_healthy",
        "banana_panama",
        "banana_yb_sigatoka",
        "groundnut_early_rust",
        "groundnut_healthy",
        "groundnut_late_leaf_spot",
        "groundnut_nutrition_deficiency",
        "groundnut_rust",
    ]

transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor()
])

def predict_disease(image_path):
    img = Image.open(image_path).convert("RGB")
    img = transform(img).unsqueeze(0).to(device)
    with torch.no_grad():
        outputs = model(img)
    pred = outputs.argmax(1).item()
    return class_names[pred]