# Configuration

import torch

# Device

DEVICE = torch.device(
    "cuda" if torch.cuda.is_available()
    else "cpu"
)

# Model Path

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "models" / "best_resnet18_v2.pth"

# Image Size

IMG_SIZE = 224

# Yoga Pose Classes

CLASS_NAMES = [
    "Bridge_Pose",
    "Chair_Pose",
    "Child_Pose",
    "Cobra_Pose",
    "Downdog_Pose",
    "Goddess_Pose",
    "Plank_Pose",
    "Tree_Pose",
    "Triangle_Pose",
    "Warrior1_Pose",
    "Warrior2_Pose"
]

# Prediction Settings

CONFIDENCE_THRESHOLD = 0.70

# MediaPipe Settings

MIN_DETECTION_CONFIDENCE = 0.5
MIN_TRACKING_CONFIDENCE = 0.5

# Frame Smoothing

SMOOTHING_WINDOW = 5

# Debug Mode

DEBUG = False