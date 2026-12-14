import json
import pytesseract
from PIL import Image
from fuzzywuzzy import fuzz

def load_medicine_data(path):
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    return data

def extract_text(image_file):
    image = Image.open(image_file)
    return pytesseract.image_to_string(image)

def find_matching_medicines(text, data, threshold=80):
    text = text.lower()
    results = {}
    for medicine_dict in data:
        for med_name, details in medicine_dict.items():
            if fuzz.partial_ratio(med_name.lower(), text) >= threshold:
                results[med_name] = details
    return results