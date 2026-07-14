# Inference Engine

import torch
import torch.nn as nn
from torchvision import models, transforms
from PIL import Image

from src.config import (
    DEVICE,
    MODEL_PATH,
    CLASS_NAMES,
    IMG_SIZE
)

# Load Trained Model

model = models.resnet18(weights=None)

model.fc = nn.Linear(
    model.fc.in_features,
    len(CLASS_NAMES)
)

model.load_state_dict(
    torch.load(
        MODEL_PATH,
        map_location=DEVICE
    )
)

print("Loading ResNet18 model...")

model = model.to(DEVICE)
model.eval()

print("✅ ResNet18 model loaded successfully.")

# Image Transform

transform = transforms.Compose([
    transforms.Resize((IMG_SIZE, IMG_SIZE)),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])

# Predict Pose

def predict_pose(image):

    if image is None:
        return None, 0.0, []

    # Support both OpenCV (NumPy) and Gradio (PIL)

    if not isinstance(image, Image.Image):
        image = Image.fromarray(image[:, :, ::-1])

    image = transform(image)

    image = image.unsqueeze(0)

    image = image.to(DEVICE)

    with torch.no_grad():

        outputs = model(image)

        probs = torch.softmax(outputs, dim=1)

        top_probs, top_indices = torch.topk(probs, 3)

        top_predictions = []

    for p, idx in zip(top_probs[0], top_indices[0]):

        pose_name = CLASS_NAMES[idx.item()]
        probability = round(p.item(), 3)

        top_predictions.append(
            (pose_name, probability)
        )

    pose = top_predictions[0][0]
    confidence = top_predictions[0][1]

    return pose, confidence, top_predictions
