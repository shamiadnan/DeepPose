# Pose Validator

def validate_pose(pose_name, angles):

    feedback = []

    if angles is None:
        return feedback

    pose = pose_name.lower()

    # Tree Pose

    if "tree" in pose:

        if abs(angles["shoulder_tilt"]) > 8:
            feedback.append("Keep shoulders level")

        if abs(angles["hip_tilt"]) > 8:
            feedback.append("Keep hips straight")

        if angles["left_knee"] < 40 and angles["right_knee"] < 40:
            feedback.append("Raise one leg")

        if abs(angles["spine"]) > 10:
            feedback.append("Keep spine straight")

    # Plank Pose

    elif "plank" in pose:

        if angles["left_hip"] < 160:
            feedback.append("Lift your hips")

        if angles["right_hip"] < 160:
            feedback.append("Lift your hips")

        if angles["left_elbow"] < 165:
            feedback.append("Straighten left arm")

        if angles["right_elbow"] < 165:
            feedback.append("Straighten right arm")

    # DownDog Pose

    elif "downdog" in pose:

        if angles["left_knee"] < 165:
            feedback.append("Straighten left knee")

        if angles["right_knee"] < 165:
            feedback.append("Straighten right knee")

        if angles["left_shoulder"] < 150:
            feedback.append("Push shoulders forward")

    # Goddess Pose

    elif "goddess" in pose:

        if angles["left_knee"] > 120:
            feedback.append("Lower your squat")

        if angles["right_knee"] > 120:
            feedback.append("Lower your squat")

        if abs(angles["shoulder_tilt"]) > 8:
            feedback.append("Level your shoulders")

    # Warrior Pose

    elif "warrior" in pose:

        if angles["left_knee"] > 120:
            feedback.append("Bend front knee")

        if abs(angles["shoulder_tilt"]) > 8:
            feedback.append("Keep shoulders level")

        if abs(angles["hip_tilt"]) > 8:
            feedback.append("Square your hips")

    # Perfect Pose

    if len(feedback) == 0:
        feedback.append("Excellent Pose")

    return feedback