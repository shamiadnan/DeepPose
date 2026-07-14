import cv2
import numpy as np
from PIL import Image

from src import feedback
from src.inference import predict_pose
from src.mediapipe_pose import detect_pose
from src.pose_cropper import crop_person      # CRITICAL: Re-imported the cropper
from src.angle_calculator import get_body_angles
from src.pose_validator import validate_pose
from src.feedback import generate_feedback
from src.config import CONFIDENCE_THRESHOLD

def process_image(image, from_gradio=False):
    """
    Complete DeepPose pipeline synchronized with main.py logic.
    Executes: Color Normalization -> MediaPipe Tracking -> Person Cropping -> ResNet Classification -> Validation.
    """
    if image is None:
        return {
            "pose": "",
            "confidence": 0.0,
            "top_predictions": [],
            "feedback": [],
            "angles": None,
            "processed_image": None
        }

    # 1. Robust Color Format Normalization (Ensure frame is ALWAYS BGR internally)
    if isinstance(image, Image.Image):
        frame = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
    elif isinstance(image, np.ndarray):
        if from_gradio:
            # Gradio webcam streams arrive in RGB -> Convert to BGR
            frame = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)
        else:
            # Local OpenCV cap.read() arrives in BGR -> Keep as-is
            frame = image.copy()
    else:
        frame = np.array(image)

    # 2. MediaPipe Landmark Detection FIRST
    processed_frame, results = detect_pose(
        frame.copy(),
        draw=True
    )

    # 3. Crop Person to remove room background before classification (Exactly like main.py!)
    if results and results.pose_landmarks:
        cropped_frame = crop_person(frame, results)
    else:
        cropped_frame = frame.copy()

    # 4. Pose Classification on the CROPPED frame
    pose, confidence, top_predictions = predict_pose(cropped_frame)

    if confidence < CONFIDENCE_THRESHOLD:
        pose = "Unknown Pose"

    # 5. Angle Calculation
    angles = get_body_angles(
        results,
        frame.shape
    )

    # 6. Pose Validation & Feedback Generation
    if confidence < CONFIDENCE_THRESHOLD:

        feedback_messages = [
        "Pose not clearly detected.",
        "Please move further back.",
        "Keep your full body visible."
    ]

    else:

        feedback_messages = validate_pose(
        pose,
        angles
    )

    feedback = generate_feedback(
        feedback_messages
    )
    
    print("=" * 50)
    print("Detected Pose:", pose)
    print(f"Confidence: {confidence*100:.1f}%")
    print("=" * 50)

    # Convert output frame back to RGB so Gradio renders true colors in the UI
    return {
        "pose": pose,
        "confidence": confidence,
        "top_predictions": top_predictions,
        "feedback": feedback,
        "angles": angles,
        "processed_image": cv2.cvtColor(
            processed_frame,
            cv2.COLOR_BGR2RGB
        )
    }