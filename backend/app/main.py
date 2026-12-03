from pathlib import Path
import io

import torch
import torch.nn as nn
from torchvision import transforms, models
from PIL import Image
from fastapi import FastAPI, File, UploadFile

CLASSES = [
    "Gray leaf spot",
    "Common rust",
    "Northern leaf blight",
    "Healthy",
]

MODEL_PATH = Path(__file__).resolve().parents[2] / "models" / "maize_model.pth"

model = models.resnet18()
model.fc = nn.Linear(model.fc.in_features, len(CLASSES))
model.load_state_dict(torch.load(MODEL_PATH, map_location="cpu"))
model.eval()

transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225]),
])

app = FastAPI(title="Shamba Msaidizi API")

@app.get("/")
def home():
    return {"message": "Shamba Msaidizi API is running"}

@app.post("/diagnose-crop")
async def diagnose_crop(file: UploadFile = File(...)):
    image = Image.open(io.BytesIO(await file.read())).convert("RGB")
    x = transform(image).unsqueeze(0)
    with torch.no_grad():
        probs = torch.softmax(model(x), dim=1)[0]
    best = int(probs.argmax())
    confidence = float(probs[best])
    return {
        "diagnosis": CLASSES[best],
        "confidence": round(confidence, 3),
        "reliable": confidence >= 0.6,
        "all_scores": {CLASSES[i]: round(float(probs[i]), 3) for i in range(len(CLASSES))},
    }
