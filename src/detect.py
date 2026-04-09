import cv2
from ultralytics import YOLO


def detect_defects(image_path, model_path='models/fabric_defect_detection/weights/best.pt', conf=0.2, imgsz=640):
    """
    Runs detection on an image and returns the annotated image.
    Uses red bounding boxes for defects as requested.
    """
    # Load the model
    try:
        model = YOLO(model_path)
    except:
        # Fallback to base model for demo if trained model doesn't exist
        print("Warning: Trained model not found. Using pretrained yolov8n.pt for demo.")
        model = YOLO('yolov8n.pt')

    # Run inference with lower confidence and higher resolution
    results = model(image_path, conf=conf, imgsz=imgsz)[0]

    # Convert to OpenCV image
    img = results.orig_img.copy()

    # Draw boxes manually to keep them RED as requested
    for box in results.boxes:
        # Get coordinates
        x1, y1, x2, y2 = map(int, box.xyxy[0])
        conf = float(box.conf[0])
        cls = int(box.cls[0])
        label = f"{model.names[cls]} {conf:.2f}"

        # Draw RED rectangle (BGR: 0, 0, 255)
        cv2.rectangle(img, (x1, y1), (x2, y2), (0, 0, 255), 3)

        # Add label
        cv2.putText(img, label, (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)

    return img, results


if __name__ == "__main__":
    import argparse
    import os

    parser = argparse.ArgumentParser(description="Detect fabric defects")
    parser.add_argument(
        "--source", type=str, default="data/images/val", help="Path to image or directory")
    parser.add_argument("--weights", type=str,
                        default="models/fabric_defect_detection/weights/best.pt", help="Path to model weights")
    parser.add_argument("--output", type=str, default="results",
                        help="Directory to save results")
    parser.add_argument("--conf", type=float, default=0.2,
                        help="Confidence threshold")
    parser.add_argument("--imgsz", type=int, default=640,
                        help="Inference resolution")
    args = parser.parse_args()

    # Create output dir
    if not os.path.exists(args.output):
        os.makedirs(args.output)

    # Resolve source path
    if os.path.isdir(args.source):
        images = [os.path.join(args.source, f) for f in os.listdir(
            args.source) if f.lower().endswith(('.jpg', '.png', '.jpeg'))]
    else:
        images = [args.source]

    if not images:
        print(f"No images found in {args.source}")
    else:
        print(f"Running detection on {len(images)} images...")
        for img_path in images:
            output_img, _ = detect_defects(
                img_path, model_path=args.weights, conf=args.conf, imgsz=args.imgsz)

            # Save the result
            save_path = os.path.join(
                args.output, f"out_{os.path.basename(img_path)}")
            cv2.imwrite(save_path, output_img)
            print(f"Saved: {save_path}")

        print(
            f"\nDetection complete. Results saved in '{args.output}' folder.")
