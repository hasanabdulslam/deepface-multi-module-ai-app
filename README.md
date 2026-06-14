# DeepFace Multi-Module AI Application

A structured Python project that combines several computer-vision tools into one application:

- **Age Detection**
- **Emotion Detection with Text**
- **Emotion Detection with Emoji**
- **Gesture-Based Calculator**
- **Simple Dashboard Launcher**

This version is reorganized into a cleaner, more professional project structure so it is easier to:
- upload to **GitHub**
- present in a **portfolio**
- continue developing later
- explain during interviews or project reviews

---
## Visual Preview

<p align="center">
  <img src="assets/images/project_overview_infographic.png" width="800">
</p>

<p align="center">
  <img src="assets/images/age_detection_infographic.png" width="800">
</p>

<p align="center">
  <img src="assets/images/emotion_text_module_infographic.png" width="800">
</p>

<p align="center">
  <img src="assets/images/emotion_emoji_module_infographic.png" width="800">
</p>

<p align="center">
  <img src="assets/images/gesture_calculator_infographic.png" width="800">
</p>
## 1) Project Idea

This project brings together multiple AI-powered modules inside one application instead of keeping them as unrelated scripts.

The goal is to show how **DeepFace**, **OpenCV**, and **hand tracking** can be used in one practical system for:
- face analysis
- emotion recognition
- age prediction
- gesture interaction
- interactive demos

---

## 2) Main Features

### A. Age Detection
The system detects a face from the webcam and estimates the person's age using DeepFace.

**Why it is useful**
- demonstrates real-time AI face analysis
- useful for interactive demos and smart system prototypes
- good example of applying pretrained models in practice

### B. Emotion Detection with Text
The system analyzes the face and writes the detected dominant emotion as text.

**Why it is useful**
- easy to understand in live demos
- useful in emotion-aware systems
- suitable for educational AI presentations

### C. Emotion Detection with Emoji
The system detects the dominant emotion and displays a corresponding emoji.

**Why it is useful**
- more visual and user-friendly
- stronger for demonstrations
- attractive for young learners and presentation settings

### D. Gesture Calculator
A touchless calculator controlled through hand gestures using webcam tracking.

**Why it is useful**
- demonstrates hand tracking and human-computer interaction
- shows a creative AI use case
- useful for smart interaction prototypes

### E. Dashboard
A simple launcher that opens all modules from one place.

**Why it is useful**
- gives the project a unified structure
- better for GitHub and presentations
- easier for others to test

---

## 3) Tech Stack

- Python
- OpenCV
- DeepFace
- NumPy
- Pillow
- cvzone
- MediaPipe
- Tkinter

---

## 4) GitHub-Ready Improvements Added

This package was reorganized to be closer to a professional project layout:

- added a clear `main.py`
- split functionality into `modules/`
- added reusable helper utilities
- moved shared settings to `config.py`
- removed dependency on the old absolute cascade path
- kept original files inside `legacy_original_files/`
- included project explanation and image assets

---

## 5) Project Structure

```text
DeepFace_GitHub_Ready_Project/
├── app/
│   ├── modules/
│   ├── utils/
│   ├── config.py
│   └── dashboard.py
├── assets/
│   ├── cascade/
│   └── images/
├── docs/
├── legacy_original_files/
├── main.py
├── requirements.txt
└── README.md
```

---

## 6) How to Run

### Install dependencies
```bash
pip install -r requirements.txt
```

### Launch dashboard
```bash
python main.py
```

### Launch a specific module
```bash
python main.py --module age
python main.py --module emotion_text
python main.py --module emotion_emoji
python main.py --module calculator
```

---

## 7) Notes Before Running

Some modules depend on:
- webcam access
- DeepFace model downloads
- correct Python environment
- system support for emoji rendering

If the emoji font is unavailable on the machine, the project falls back to normal text rendering.

---



---

## 8) Project Image Gallery

The repository includes ready-to-use English explanatory images inside:

```text
assets/images/
```

Main visual files:
- `project_overview_infographic.png`
- `age_detection_infographic.png`
- `emotion_text_module_infographic.png`
- `emotion_emoji_module_infographic.png`
- `gesture_calculator_infographic.png`
- `deepface_project_dashboard.png`
- `age_detection_module.png`
- `emotion_analysis_with_text.png`
- `emotion_analysis_with_emoji.png`
- `gesture_calculator_module.png`

These images can be used in:
- GitHub README screenshots
- portfolio pages
- PDF reports
- LinkedIn posts
- presentation slides

## 9) Original Files Included

The folder `legacy_original_files/` contains your original script versions for reference.

This is useful because:
- your original work is preserved
- future comparison is easy
- you can keep both the raw and cleaned versions

---

## 10) Suggested Next Step After GitHub Upload

After uploading this version, the next professional improvements could be:

- add a nicer GUI design
- convert the project to a web app using Flask or Streamlit
- add screenshots/GIFs to GitHub
- add error logging
- package each module more cleanly
- add tests for shared helper functions

---

## 11) Recommended GitHub Repository Name

Suggested repository names:
- `deepface-multi-module-ai-app`
- `deepface-ai-toolkit`
- `ai-face-analysis-and-gesture-calculator`
- `deepface-dashboard-project`

---

## 12) Summary

This project is strong because it shows more than one AI function in one system:
- age analysis
- emotion recognition
- visual emoji feedback
- gesture-based interaction

That makes it suitable for:
- AI portfolios
- GitHub presentation
- internship/job demonstrations
- educational technology showcases
