from flask import Flask, render_template, request, send_file
import os
import aspose.words as aw  # For Office to PDF
from PIL import Image      # For Images to PDF

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/convert', methods=['POST'])
def convert():
    file = request.files['file']
    if not file: return "No file uploaded"

    filename = file.filename
    ext = filename.split('.')[-1].lower()
    input_path = os.path.join(UPLOAD_FOLDER, filename)
    file.save(input_path)
    output_path = os.path.join(UPLOAD_FOLDER, "converted_file.pdf")

    try:
        # 1. Office Files (DOCX, DOC, HTML) to PDF
        if ext in ['docx', 'doc', 'txt', 'rtf']:
            doc = aw.Document(input_path)
            doc.save(output_path)
        
        # 2. Images (JPG, PNG) to PDF
        elif ext in ['jpg', 'jpeg', 'png']:
            img = Image.open(input_path)
            img_converted = img.convert('RGB')
            img_converted.save(output_path)
            
        else:
            return "Format not supported yet!"

        return send_file(output_path, as_attachment=True)
    except Exception as e:
        return f"Error: {str(e)}"

if __name__ == "__main__":
    app.run(debug=True)
