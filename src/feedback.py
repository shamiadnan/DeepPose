# Feedback Generator

def generate_feedback(feedback_list):

    if feedback_list is None:
        return []

    output = []

    for message in feedback_list:

        if message == "Excellent Pose":

            output.append(
                ("SUCCESS", message)
            )

        elif "Straighten" in message \
             or "Keep" in message \
             or "Move" in message \
             or "Square" in message \
             or "Lift" in message \
             or "Raise" in message \
             or "Push" in message \
             or "Lower" in message \
             or "Bend" in message:

            output.append(
                ("WARNING", message)
            )

        else:

            output.append(
                ("INFO", message)
            )

    return output