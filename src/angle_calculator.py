# Angle Calculator

import math
import mediapipe as mp

mp_pose = mp.solutions.pose


# Calculate Angle Between Three Points

def calculate_angle(a, b, c):

    ax, ay = a
    bx, by = b
    cx, cy = c

    radians = math.atan2(
        cy - by,
        cx - bx
    ) - math.atan2(
        ay - by,
        ax - bx
    )

    angle = abs(
        math.degrees(radians)
    )

    if angle > 180:
        angle = 360 - angle

    return angle

# Calculate Inclination Between Two Points

def calculate_inclination(a, b):

    ax, ay = a
    bx, by = b

    angle = math.degrees(
        math.atan2(
            by - ay,
            bx - ax
        )
    )

    return angle

# Extract All Useful Body Angles

def get_body_angles(results, frame_shape):

    if results.pose_landmarks is None:
        return None

    h, w = frame_shape[:2]

    lm = results.pose_landmarks.landmark

    def point(index):

        landmark = lm[index]

        return (
            landmark.x * w,
            landmark.y * h
        )

    angles = {}

    # ELBOW
    
    angles["left_elbow"] = calculate_angle(
        point(mp_pose.PoseLandmark.LEFT_SHOULDER.value),
        point(mp_pose.PoseLandmark.LEFT_ELBOW.value),
        point(mp_pose.PoseLandmark.LEFT_WRIST.value)
    )

    angles["right_elbow"] = calculate_angle(
        point(mp_pose.PoseLandmark.RIGHT_SHOULDER.value),
        point(mp_pose.PoseLandmark.RIGHT_ELBOW.value),
        point(mp_pose.PoseLandmark.RIGHT_WRIST.value)
    )

    # SHOULDER

    angles["left_shoulder"] = calculate_angle(
        point(mp_pose.PoseLandmark.LEFT_ELBOW.value),
        point(mp_pose.PoseLandmark.LEFT_SHOULDER.value),
        point(mp_pose.PoseLandmark.LEFT_HIP.value)
    )

    angles["right_shoulder"] = calculate_angle(
        point(mp_pose.PoseLandmark.RIGHT_ELBOW.value),
        point(mp_pose.PoseLandmark.RIGHT_SHOULDER.value),
        point(mp_pose.PoseLandmark.RIGHT_HIP.value)
    )

    # HIP

    angles["left_hip"] = calculate_angle(
        point(mp_pose.PoseLandmark.LEFT_SHOULDER.value),
        point(mp_pose.PoseLandmark.LEFT_HIP.value),
        point(mp_pose.PoseLandmark.LEFT_KNEE.value)
    )

    angles["right_hip"] = calculate_angle(
        point(mp_pose.PoseLandmark.RIGHT_SHOULDER.value),
        point(mp_pose.PoseLandmark.RIGHT_HIP.value),
        point(mp_pose.PoseLandmark.RIGHT_KNEE.value)
    )

    # KNEE
    
    angles["left_knee"] = calculate_angle(
        point(mp_pose.PoseLandmark.LEFT_HIP.value),
        point(mp_pose.PoseLandmark.LEFT_KNEE.value),
        point(mp_pose.PoseLandmark.LEFT_ANKLE.value)
    )

    angles["right_knee"] = calculate_angle(
        point(mp_pose.PoseLandmark.RIGHT_HIP.value),
        point(mp_pose.PoseLandmark.RIGHT_KNEE.value),
        point(mp_pose.PoseLandmark.RIGHT_ANKLE.value)
    )

    # ANKLE

    angles["left_ankle"] = calculate_angle(
        point(mp_pose.PoseLandmark.LEFT_KNEE.value),
        point(mp_pose.PoseLandmark.LEFT_ANKLE.value),
        point(mp_pose.PoseLandmark.LEFT_FOOT_INDEX.value)
    )

    angles["right_ankle"] = calculate_angle(
        point(mp_pose.PoseLandmark.RIGHT_KNEE.value),
        point(mp_pose.PoseLandmark.RIGHT_ANKLE.value),
        point(mp_pose.PoseLandmark.RIGHT_FOOT_INDEX.value)
    )

    # SHOULDER TILT
    
    left_shoulder = point(mp_pose.PoseLandmark.LEFT_SHOULDER.value)
    right_shoulder = point(mp_pose.PoseLandmark.RIGHT_SHOULDER.value)

    angles["shoulder_tilt"] = calculate_inclination(
        left_shoulder,
        right_shoulder
    )

    # HIP TILT
    
    left_hip = point(mp_pose.PoseLandmark.LEFT_HIP.value)
    right_hip = point(mp_pose.PoseLandmark.RIGHT_HIP.value)

    angles["hip_tilt"] = calculate_inclination(
        left_hip,
        right_hip
    )

    # SPINE INCLINATION
    
    shoulder_center = (
        (left_shoulder[0] + right_shoulder[0]) / 2,
        (left_shoulder[1] + right_shoulder[1]) / 2
    )

    hip_center = (
        (left_hip[0] + right_hip[0]) / 2,
        (left_hip[1] + right_hip[1]) / 2
    )

    angles["spine"] = calculate_inclination(
        shoulder_center,
        hip_center
    )

    return angles