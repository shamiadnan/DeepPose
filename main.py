# Live Yoga Pose Recognition System

import cv2
import time

from src.inference import predict_pose
from src.mediapipe_pose import detect_pose
from src.pose_cropper import crop_person
from src.angle_calculator import get_body_angles
from src.pose_validator import validate_pose
from src.feedback import generate_feedback
from src.ui import draw_ui

# Camera Configuration

CAMERA_INDEX = 0
CONFIDENCE_THRESHOLD = 0.70

# Initialize Camera

cap = cv2.VideoCapture(CAMERA_INDEX)

if not cap.isOpened():
    print("Unable to open camera.")
    exit()

print("=" * 50)
print("DeepPose Started")
print("Press Q to Exit")
print("=" * 50)

prev_time = time.time()

# Main Loop

while True:

    success, frame = cap.read()

    if not success:
        print("Failed to read frame.")
        break

    # Detect Pose

    frame, results = detect_pose(frame)

    # Crop Person

    cropped_frame = crop_person(
        frame,
        results
    )

    # Predict Pose

    pose, confidence, top_predictions = predict_pose(
        cropped_frame
    )

    if confidence < CONFIDENCE_THRESHOLD:
        pose = "Unknown Pose"

    # Calculate Angles

    angles = get_body_angles(
        results,
        frame.shape
    )

    # Validate Pose

    feedback = validate_pose(
        pose,
        angles
    )

    # Generate Feedback

    feedback = generate_feedback(
        feedback
    )

    # FPS

    current_time = time.time()

    fps = 1 / (current_time - prev_time)

    prev_time = current_time

    # Draw User Interface

    frame = draw_ui(
        frame,
        pose,
        confidence,
        fps,
        feedback,
        top_predictions
    )

    # Display

    cv2.imshow(
        "DeepPose",
        frame
    )

    # Debug Window

    cv2.imshow(
        "Cropped Person",
        cropped_frame
    )

    # Exit

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# Cleanup

cap.release()
cv2.destroyAllWindows()