document.addEventListener('DOMContentLoaded', () => {
    const fileInput = document.getElementById('file-input');
    const dropArea = document.getElementById('drop-area');
    const confSlider = document.getElementById('confidence');
    const confValue = document.getElementById('conf-value');
    
    const loadingEl = document.getElementById('loading');
    const resultsArea = document.getElementById('results-area');
    const originalImg = document.getElementById('original-img');
    const resultImg = document.getElementById('result-img');
    const summarySection = document.getElementById('summary-section');

    let currentFile = null;

    // Update slider value display
    confSlider.addEventListener('input', (e) => {
        confValue.textContent = parseFloat(e.target.value).toFixed(3);
        if (currentFile) {
            processImage(currentFile);
        }
    });

    // Handle drag and drop
    dropArea.addEventListener('dragover', (e) => {
        e.preventDefault();
        dropArea.classList.add('dragover');
    });

    dropArea.addEventListener('dragleave', () => {
        dropArea.classList.remove('dragover');
    });

    dropArea.addEventListener('drop', (e) => {
        e.preventDefault();
        dropArea.classList.remove('dragover');
        
        if (e.dataTransfer.files.length > 0) {
            currentFile = e.dataTransfer.files[0];
            processImage(currentFile);
        }
    });

    // Handle file input click
    fileInput.addEventListener('change', (e) => {
        if (e.target.files.length > 0) {
            currentFile = e.target.files[0];
            processImage(currentFile);
        }
    });

    function processImage(file) {
        // Show original image preview immediately
        const reader = new FileReader();
        reader.onload = (e) => {
            originalImg.src = e.target.result;
        };
        reader.readAsDataURL(file);

        // Prepare UI state
        resultsArea.classList.add('hidden');
        loadingEl.classList.remove('hidden');

        // Prepare form data
        const formData = new FormData();
        formData.append('file', file);
        formData.append('confidence', confSlider.value);

        // Send to backend
        fetch('/detect', {
            method: 'POST',
            body: formData
        })
        .then(response => response.json())
        .then(data => {
            loadingEl.classList.add('hidden');
            
            if (data.error) {
                alert('Error: ' + data.error);
                return;
            }

            // Show result image
            resultImg.src = 'data:image/jpeg;base64,' + data.image_b64;
            
            // Build summary HTML
            let summaryHtml = '';
            if (data.num_defects > 0) {
                summaryHtml = `
                    <div class="summary-alert error">
                        <strong>⚠️ ${data.num_defects} defects detected in the fabric.</strong>
                        <ul class="defects-list">
                            ${data.defects.map((d, i) => `<li>Defect ${i+1}: ${d.class} (Confidence: ${d.confidence.toFixed(2)})</li>`).join('')}
                        </ul>
                    </div>
                `;
            } else {
                summaryHtml = `
                    <div class="summary-alert success">
                        <strong>✅ No defects detected. Fabric looks good!</strong>
                    </div>
                `;
            }
            summarySection.innerHTML = summaryHtml;
            
            // Display container
            resultsArea.classList.remove('hidden');
        })
        .catch(error => {
            console.error('Error:', error);
            loadingEl.classList.add('hidden');
            alert('An error occurred during detection.');
        });
    }
});
