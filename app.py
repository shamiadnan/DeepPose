import os
import gradio as gr
import numpy as np
from PIL import Image

from src.pipeline import process_image

# Yoga Pose Classes
POSES = [
    "Bridge_Pose", "Chair_Pose", "Child_Pose", "Cobra_Pose",
    "Downdog_Pose", "Goddess_Pose", "Plank_Pose", "Tree_Pose",
    "Triangle_Pose", "Warrior1_Pose", "Warrior2_Pose"
]

REFERENCE_DIR = "assets/reference_poses"

def load_reference_image(pose_name):
    image_path = os.path.join(REFERENCE_DIR, f"{pose_name}.jpg")
    if os.path.exists(image_path):
        return image_path
    return None

def predict_stream(image):
    if image is None:
        blank_frame = np.zeros((480, 640, 3), dtype=np.uint8)
        # Returned 7 values to match the 7 outputs
        return blank_frame, "Waiting for camera...", "0.0%", "", "Initializing...", "Please stand in front of the camera.", ""

    try:
        result = process_image(image, from_gradio=True)

        pose = result.get("pose", "Unknown").replace("_", " ")
        confidence = f"{result.get('confidence', 0.0) * 100:.2f}%"

        top_preds_list = result.get("top_predictions", [])
        top_predictions = "\n".join(
            [f"{name} : {score * 100:.2f}%" for name, score in top_preds_list]
        )

        angles = result.get("angles", None)
        if angles is None:
            angle_text = "Pose not detected."
        else:
            angle_text = "\n".join(
                [f"{k.replace('_',' ').title()} : {v:.1f}°" for k, v in angles.items()]
            )

        feedback_list = result.get("feedback", [])
        feedback = "\n".join(message for _, message in feedback_list)
        
        processed_image = result.get("processed_image", image)

        # Returned 7 values here
        return processed_image, pose, confidence, top_predictions, angle_text, feedback, feedback

    except Exception as e:
        print(f"Frame Error: {str(e)}")
        fallback_frame = image if isinstance(image, np.ndarray) else np.array(image)
        # Returned 7 values here
        return fallback_frame, "Tracking Error", "0.0%", "", "Recalibrating...", "Check lighting or position.", ""

# Gradio UI Layout
with gr.Blocks(theme=gr.themes.Soft()) as demo:
    gr.Markdown("# 🧘 DeepPose : AI-Based Yoga Recognition and Correction System")

    with gr.Row():
        with gr.Column(scale=1):
            pose_choice = gr.Dropdown(choices=POSES, value="Tree_Pose", label="1. Select Target Pose")
            reference_image = gr.Image(value=load_reference_image("Tree_Pose"), label="Reference Guide", interactive=False, height=260)
            
            with gr.Group():
                gr.Markdown("#### 📹 Camera Viewfinder")
                webcam_input = gr.Image(sources=["webcam"], streaming=True, type="numpy", height=180, show_label=False)

            with gr.Accordion("📁 Static Photo Analysis", open=False):
                upload_input = gr.Image(label="Upload Image", sources=["upload", "clipboard"], type="numpy", height=180)
                predict_btn = gr.Button("Analyze Photo", variant="secondary")

        with gr.Column(scale=2):
            output_image = gr.Image(label="Live AI HUD", interactive=False, height=500)
            with gr.Row():
                detected_pose = gr.Textbox(label="Detected Pose", scale=1)
                confidence = gr.Textbox(label="Confidence", scale=1)
            with gr.Row():
                feedback_box = gr.Textbox(label="Coaching Guidance", lines=4, scale=2)
                top_predictions_box = gr.Textbox(label="Top Predictions", lines=4, scale=1)
                angles_box = gr.Textbox(label="Joint Angles", lines=4, scale=1)
            voice_feedback = gr.Textbox(visible=False)

    # --- Bindings ---
    pose_choice.change(fn=load_reference_image, inputs=pose_choice, outputs=reference_image)

    webcam_input.stream(
        fn=predict_stream,
        inputs=[webcam_input],
        outputs=[output_image, detected_pose, confidence, top_predictions_box, angles_box, feedback_box, voice_feedback],
        stream_every=0.15
    )

    predict_btn.click(
        fn=predict_stream,
        inputs=[upload_input],
        outputs=[output_image, detected_pose, confidence, top_predictions_box, angles_box, feedback_box, voice_feedback]
    )

    voice_feedback.change(
        None, inputs=voice_feedback, outputs=None,
        js="""
        (text) => {
            if (!text) return;
            window.speechSynthesis.cancel();
            const speech = new SpeechSynthesisUtterance(text);
            speech.rate = 1.05;
            window.speechSynthesis.speak(speech);
        }
        """
    )

if __name__ == "__main__":
    if os.environ.get("COLAB_GPU"):
        # Google Colab
        demo.launch(
            share=True,
            debug=True
        )
    else:
        # VS Code / Local PC
        demo.launch(
            inbrowser=True,
            debug=True
        )