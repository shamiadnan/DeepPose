# 🧘 DeepPose

## AI-Based Yoga Pose Recognition and Correction System

DeepPose is an AI-powered yoga pose recognition and correction system developed as a Final Year B.Tech Computer Science Engineering project. The system combines Deep Learning and Computer Vision to classify yoga poses, estimate human body landmarks, calculate joint angles, validate posture, and provide real-time corrective feedback.

---

## 📌 Features

- 🧠 ResNet18-based Yoga Pose Classification
- 🦴 MediaPipe Pose Estimation (33 Body Landmarks)
- 📐 Joint Angle Calculation
- ✅ Rule-Based Pose Validation
- 💬 Intelligent Corrective Feedback
- 🔊 Voice Feedback using Browser Speech Synthesis
- 🖼️ Reference Yoga Pose Images
- 📷 Image Upload Support
- 🎥 Webcam Support
- 📊 Confidence Score
- 🥇 Top-3 AI Predictions
- 🌐 Web Interface using Gradio

---

## 🏗️ System Architecture

```text
Input Image / Webcam
          │
          ▼
     Image Preprocessing
          │
          ▼
  ResNet18 Pose Classification
          │
          ▼
   MediaPipe Pose Detection
          │
          ▼
   33 Human Body Landmarks
          │
          ▼
 Joint Angle Calculation
          │
          ▼
 Rule-Based Pose Validation
          │
          ▼
 Corrective Feedback
          │
          ▼
 Browser Voice Feedback
```

---

## 🧠 AI Model

- Model: ResNet18
- Framework: PyTorch
- Transfer Learning: Yes
- Input Size: 224 × 224
- Number of Classes: 11

### Supported Yoga Poses

- Bridge Pose
- Chair Pose
- Child Pose
- Cobra Pose
- Downward Dog Pose
- Goddess Pose
- Plank Pose
- Tree Pose
- Triangle Pose
- Warrior I Pose
- Warrior II Pose

---

## 🛠️ Technologies Used

- Python
- PyTorch
- TorchVision
- OpenCV
- MediaPipe
- NumPy
- Pillow
- Gradio

---

## 📁 Project Structure

```text
DeepPose/
│
├── app.py
├── main.py
├── requirements.txt
├── README.md
│
├── assets/
│   └── reference_poses/
│
├── models/
│   └── best_resnet18_v2.pth
│
└── src/
    ├── config.py
    ├── inference.py
    ├── mediapipe_pose.py
    ├── angle_calculator.py
    ├── pose_validator.py
    ├── feedback.py
    ├── pipeline.py
    ├── pose_cropper.py
    └── ui.py
```

---

## 🚀 Installation

Create a virtual environment and install the dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python app.py
```

---

## 📊 Output

The application provides:

- Detected Yoga Pose
- Confidence Score
- Top-3 AI Predictions
- Joint Angles
- Corrective Feedback
- Voice Guidance

---

## 🎯 Future Improvements

- Live Pose Tracking
- Pose Progress Analysis
- Session History
- Mobile Application
- Personalized Yoga Trainer
- Cloud Deployment

---

## 👨‍💻 Developed By

### **Adnan Shami**

Final Year B.Tech (Computer Science & Engineering)

AI-Based Yoga Pose Recognition and Correction System (DeepPose)

---

## 📄 License

This project is developed for educational and academic purposes.
