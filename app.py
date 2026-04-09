import os
import io
import base64
from PIL import Image
import numpy as np
from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from src.detect import detect_defects

app = Flask(__name__)
CORS(app)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/detect', methods=['POST'])
def detect():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part'}), 400
        
    file = request.files['file']
    conf_threshold = float(request.form.get('confidence', 0.2))
    
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
        
    if file:
        # Save temp file
        temp_path = "temp_input.jpg"
        image = Image.open(file.stream)
        image = image.convert("RGB")
        image.save(temp_path)
        
        # Run detection
        output_img, results = detect_defects(temp_path, conf=conf_threshold, imgsz=640)
        
        # Convert annotated image to base64
        import cv2
        _, buffer = cv2.imencode('.jpg', output_img)
        img_base64 = base64.b64encode(buffer).decode('utf-8')
        
        # Format results
        defects = []
        for box in results.boxes:
            defects.append({
                'class': results.names[int(box.cls[0])],
                'confidence': float(box.conf[0])
            })
            
        return jsonify({
            'success': True,
            'image_b64': img_base64,
            'defects': defects,
            'num_defects': len(defects)
        })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
