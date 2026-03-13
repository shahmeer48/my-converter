from flask import Flask, render_template, request, send_file
import os
from PIL import Image

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/convert', methods=['POST'])
def convert():
    if 'file' not in request.files:
        return "No file uploaded"
    
    file = request.files['file']
    if file.filename == '':
        return "No selected file"

    filename = file.filename
    ext = filename.split('.')[-1].lower()
    input_path = os.path.join(UPLOAD_FOLDER, filename)
    file.save(input_path)
    
    output_filename = "converted_file.pdf"
    output_path = os.path.join(UPLOAD_FOLDER, output_filename)

    try:
        # Image to PDF Conversion
        if ext in ['jpg', 'jpeg', 'png']:
            img = Image.open(input_path)
            img_converted = img.convert('RGB')
            img_converted.save(output_path)
            return send_file(output_path, as_attachment=True)
        else:
            return "Only Image to PDF is supported on this free server!"
            
    except Exception as e:
        return f"Error: {str(e)}"

if __name__ == "__main__":
    app.run(debug=True)
