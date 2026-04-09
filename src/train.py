from ultralytics import YOLO
import os

import argparse


def train_model(data_yaml="data/dataset.yaml", epochs=2, imgsz=320):
    """
    Trains the YOLOv8 model for fabric defect detection.
    Short training run for demonstration.
    """
    # Load a pretrained YOLOv8n model
    model = YOLO('yolov8n.pt')

    # Train the model
    project_path = os.path.abspath('models')
    results = model.train(
        data=data_yaml,
        epochs=epochs,
        imgsz=imgsz,
        plots=True,
        project=project_path,
        name='fabric_defect_detection',
        exist_ok=True  # Overwrite if exists
    )
    print(f"Training finished. Model saved in models/fabric_defect_detection/weights/best.pt")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--epochs", type=int, default=30)
    parser.add_argument("--imgsz", type=int, default=320)
    args = parser.parse_args()

    # Ensure data/dataset.yaml exists before running
    if os.path.exists("data/dataset.yaml"):
        train_model(epochs=args.epochs, imgsz=args.imgsz)
    else:
        print("Error: data/dataset.yaml not found. Please prepare the dataset first.")
