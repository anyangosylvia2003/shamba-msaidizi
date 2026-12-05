from pathlib import Path
import io
from urllib.parse import quote
from pydantic import BaseModel
from backend.app.livestock import CONDITIONS, RED_FLAGS, DEFAULT_ADVICE

import torch
import torch.nn as nn
from torchvision import transforms, models
from PIL import Image
import tempfile
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import FileResponse
from gtts import gTTS
from backend.app.advice import ADVICE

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
    diagnosis = CLASSES[best]
    reliable = confidence >= 0.6
    return {
        "diagnosis": CLASSES[best],
        "confidence": round(confidence, 3),
        "audio_url": f"/advice-audio?diagnosis={diagnosis.replace(' ', '%20')}&lang=sw" if reliable else None,
        "reliable": confidence >= 0.6,
        "all_scores": {CLASSES[i]: round(float(probs[i]), 3) for i in range(len(CLASSES))},
        "advice": ADVICE.get(CLASSES[best], {}),
    }
@app.get("/advice-audio")
def advice_audio(diagnosis: str, lang: str = "sw"):
    text = ADVICE.get(diagnosis, {}).get(lang)
    if text is None:
        raise HTTPException(status_code=404, detail="No advice for that diagnosis or language")
    path = Path(tempfile.gettempdir()) / f"advice_{abs(hash((diagnosis, lang)))}.mp3"
    gTTS(text=text, lang=lang).save(str(path))
    return FileResponse(path, media_type="audio/mpeg")

@app.get("/app")
def web_app():
    return FileResponse(Path(__file__).resolve().parents[2] / "frontend" / "index.html")

class TriageRequest(BaseModel):
        animal: str
        signs: list[str]

@app.post("/triage-livestock")
def triage_livestock(req: TriageRequest):
        animal = req.animal.lower().strip()
        signs = [s.lower().strip() for s in req.signs]
        red_flags = [s for s in signs if s in RED_FLAGS]

        best_name, best_score = None, 0
        for name, c in CONDITIONS.items():
             if animal not in c["animals"]:
                  continue
             score = len([s for s in signs if s in c["signs"]])
             if score > best_score:
                  best_name, best_score = name, score

        if best_name and best_score >= 2:
             match = CONDITIONS[best_name]
             advice = {"en": match["en"], "sw": match["sw"]}
             urgency = match["urgency"]
        else:
             best_name = None
             advice = dict(DEFAULT_ADVICE)
             urgency = "unknown"                       

        if red_flags:
            urgency = "vet_now"
            advice = {
                "en": "Danger signs seen. Call a vet immediately." + advice["en"],
                "sw": "Dalili hatari zimeonekana. Muite daktari wa mifugo mara moja." + advice["sw"],

            }

        return {
            "animal": animal,
            "possible_condition": best_name,
            "urgency": urgency,
            "red_flags": red_flags,
            "advice": advice,
        }       

@app.get("/livestock-options")
def livestock_options():
     options = {}
     for c in CONDITIONS.values():
          for a in c["animals"]:
               options.setdefault(a, [])
               for s in c["signs"]:
                    if s not in options[a]:
                         options[a].append(s)
     for a in options:
          for flag in RED_FLAGS:
               if flag not in options[a]:
                    options[a].append(flag)
     return options

@app.get("/speak")
def speak(text: str, lang: str = "sw"):
     if lang not in ("sw", "en") or len(text) > 700:
          raise HTTPException(status_code=400, detail="Invalid request")
     path = Path(tempfile.gettempdir()) / f"speak_{abs(hash((text, lang)))}.mp3"
     gTTS(text=text, lang=lang).save(str(path))
     return FileResponse(path, media_type="audio/mpeg")                                    

