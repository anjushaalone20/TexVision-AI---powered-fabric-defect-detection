# 🧵 Fabric Defect Detection AI

A high-precision, real-time system to detect defects in fabric (Hole, Oil, Crack, Stain, Damage) using **YOLOv8**. This project features a modern Flask-based web interface for easy interaction and vision-based quality control.

---

## 📊 Dataset Download
To run this project, you need a dataset formatted for YOLOv8. You can download the recommended dataset here:
- **[Fabric Defects Object Detection Dataset (Figshare)](https://figshare.com/articles/dataset/Fabric_Defects_Object_Detection_Dataset/27043324)**

> [!NOTE]
> The dataset should be placed in the `data/` directory. Ensure `data/dataset.yaml` points to the correct paths on your local machine.

---

## 📂 Full Project Structure

```text
fabric/
├── app.py              # Main Flask server (Routes & API logic)
├── src/
│   ├── detect.py       # Core detection engine (YOLOv8 Wrapper)
│   └── train.py        # Model training script for custom datasets
├── models/             # Directory for .pt model weights
│   └── yolov8n.pt      # Pre-trained YOLOv8 Nano weights
├── data/               # Dataset configuration and local data
│   ├── dataset.yaml    # YOLOv8 metadata (classes, paths)
│   ├── images/         # Training & Validation images
│   └── labels/         # YOLO format label files (.txt)
├── templates/          # Backend templates
│   └── index.html      # Main application UI
├── static/             # Frontend assets
│   ├── style.css       # Modern CSS (Glassmorphism, Responsiveness)
│   └── script.js       # Frontend logic (AJAX uploads, Sliders)
├── results/            # (Generated) Training results and plots
├── requirements.txt    # List of required Python packages
├── LICENSE             # MIT License file
├── .gitignore          # Files protected from Git tracking
└── README.md           # This documentation
```

---

## 🚀 Full Project Running Process

Follow these steps exactly to get the system up and running:

### 1. Prerequisites
- **Python 3.8+** installed on your system.
- **Git** (optional, for cloning).

### 2. Set Up Environment (Recommended)
Create a virtual environment to avoid dependency conflicts:
```bash
python -m venv venv
# Activate on Windows:
.\venv\Scripts\activate
# Activate on Mac/Linux:
source venv/bin/activate
```

### 3. Install Dependencies
Install all required libraries including Flask, Ultralytics, and OpenCV:
```bash
pip install -r requirements.txt
```

### 4. Prepare the Model
Ensure you have the YOLOv8 model weights (`yolov8n.pt` or your custom `best.pt`) inside the `models/` folder or the root directory as specified in `app.py`.

### 5. Launch the Application
Start the Flask development server:
```bash
python app.py
```

### 6. Access the UI
Open your web browser and go to:
[http://127.0.0.1:5000](http://127.0.0.1:5000)

---

## 🛠️ How to Train Your Own Model
1. Organize your data into `data/images` and `data/labels`.
2. Configure `data/dataset.yaml` with your class names and paths.
3. Run the training command:
   ```bash
   python src/train.py --epochs 50 --imgsz 640
   ```
4. The best model will be saved in `models/fabric_defect_detection/weights/best.pt`.

---

## 🚀 Installation & Setup

To get a local copy up and running, follow these steps:

### 1. Clone the repository
```bash
git clone https://github.com/anjushaalone20/TexVision-AI---powered-fabric-defect-detection.git
cd TexVision-AI---powered-fabric-defect-detection
```

### 2. Set Up Environment

---

## ✨ Features
- **Modern Interface**: Clean, responsive UI with a glassmorphism aesthetic.
- **Drag & Drop**: Seamless image uploading.
- **Side-by-Side View**: Compare results instantly with the original image.
- **Sensitivity Slider**: Real-time adjustment of confidence thresholds.
- **Fast Inference**: Optimized for CPU/GPU using the YOLOv8 nano backbone.

---

## 📜 License
This project is licensed under the **MIT License**. See the `LICENSE` file for details.

---

*Developed with ❤️ for Textile Industry Automation.*
