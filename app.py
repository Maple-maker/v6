
from flask import Flask, render_template, request, send_file
from dd1750_core import generate_dd1750
import os

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    bom_file = request.files['bom']
    template_file = request.files['template']
    start_page = int(request.form.get('start_page', 0))

    bom_path = os.path.join(UPLOAD_FOLDER, bom_file.filename)
    template_path = os.path.join(UPLOAD_FOLDER, template_file.filename)
    bom_file.save(bom_path)
    template_file.save(template_path)

    output_path = generate_dd1750(bom_path, template_path, start_page)
    return send_file(output_path, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)
