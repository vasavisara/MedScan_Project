from flask import Flask, render_template, request
from PIL import Image
import pytesseract
import json
import difflib
import os

app = Flask(__name__)

# Load the medicine data
with open('data/medicine_data.json', 'r', encoding='utf-8') as f:
    medicine_db = json.load(f)[0]

def extract_text_from_image(image_path):
    image = Image.open(image_path)
    return pytesseract.image_to_string(image)

def find_medicines(text, medicine_db):
    matches = []
    for med in medicine_db:
        if med.lower() in text.lower():
            matches.append(med)
        else:
            close = difflib.get_close_matches(med.lower(), text.lower().split(), n=1, cutoff=0.9)
            if close:
                matches.append(med)
    return list(set(matches))

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/process', methods=['POST'])
def process():
    language = request.form.get('language', 'en')
    manual_name = request.form.get('manual_name', '').strip()
    image_file = request.files.get('image')

    medicine_names = []

    if image_file and image_file.filename != '':
        image_path = os.path.join('static', 'uploaded_image.jpg')
        image_file.save(image_path)
        text = extract_text_from_image(image_path)
        medicine_names = find_medicines(text, medicine_db)
    elif manual_name:
        for med in medicine_db:
            if med.lower() == manual_name.lower():
                medicine_names = [med]
                break
            else:
                close = difflib.get_close_matches(manual_name.lower(), [med.lower() for med in medicine_db], n=1, cutoff=0.9)
                if close and med.lower() == close[0]:
                    medicine_names = [med]
                    break

    if not medicine_names:
        return render_template('result.html', medicines=[], message="No matching medicine found.")

    results = []
    for name in medicine_names:
        details = medicine_db[name]
        translated = {
            "name": name,
            "purpose": details["purpose"].get(language, details["purpose"]["en"]),
            "dose": details["dose"].get(language, details["dose"]["en"]),
            "age_group": details["age_group"].get(language, details["age_group"]["en"]),
            "consumption_time": details["consumption_time"].get(language, details["consumption_time"]["en"]),
            "frequency": details["frequency"].get(language, details["frequency"]["en"])
        }
        results.append(translated)

    return render_template('result.html', medicines=results, message=None)

if __name__ == '__main__':
    app.run(debug=True)