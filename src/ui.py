# User Interface

import cv2


def draw_ui(
    frame,
    pose,
    confidence,
    fps,
    feedback,
    top_predictions
):
    
    display_pose = pose.replace("_", " ")
    
    # Title

    cv2.putText(
        frame,
        "DeepPose",
        (20, 35),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 255),
        2
    )

    # Pose Name

    cv2.putText(
        frame,
        f"Pose : {display_pose}",
        (20, 75),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.75,
        (0, 255, 0),
        2
    )

    # Confidence

    cv2.putText(
        frame,
        f"Confidence : {confidence*100:.1f} %",
        (20, 105),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.65,
        (255, 255, 0),
        2
    )

    # FPS

    cv2.putText(
        frame,
        f"FPS : {int(fps)}",
        (20, 135),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.65,
        (0, 165, 255),
        2
    )

    # Top 3 Predictions

    y = 175

    cv2.putText(
        frame,
        "Top Predictions",
        (20, y),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.65,
        (255, 255, 255),
        2
    )

    y += 30

    for pose_name, score in top_predictions:

        display_name = pose_name.replace("_", " ")

        cv2.putText(
            frame,
            f"{display_name} : {score*100:.1f} %",
            (20, y),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            (200, 200, 200),
            2
        )

        y += 25

    # Feedback

    y += 20

    cv2.putText(
        frame,
        "Feedback",
        (20, y),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 255, 255),
        2
    )

    y += 30

    for status, message in feedback:

        if status == "SUCCESS":
            color = (0,255,0)

        elif status == "WARNING":
            color = (0,255,255)

        else:
            color = (0,0,255)

        cv2.putText(
            frame,
            message,
            (20, y),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            color,
            2
        )

        y += 25

    return frame