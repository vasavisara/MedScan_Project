MedScan – Medicine Information System

MedScan is a Python-based web application designed to provide medicine-related information through image-based text recognition and multilingual support.
Features
- Medicine text extraction using OCR.
- Medicine identification using fuzzy matching.
- Medicine information retrieval from a JSON database.
- Multilingual support in English, Hindi, and Telugu.
- Web-based interface for uploading medicine images.

Technologies Used
- Python
- Flask
- OCR (Optical Character Recognition)
- JSON
- HTML
- Fuzzy Matching

Project Structure
MedScan_Project/
│
├── app.py
├── medscan_core.py
├── requirements.txt
├── data/
│   └── medicine_data.json
├── images/
├── static/
└── templates/
    ├── index.html
    └── result.html

Installation and Setup
1. Clone this repository:
git clone YOUR_GITHUB_REPOSITORY_URL
2. Open the project folder:
cd MedScan_Project
3. Install the required dependencies:
pip install -r requirements.txt
4. Run the application:
python app.py
5. Open your browser and visit:
http://127.0.0.1:5000/

Project Duration
January 2025 – April 2025

Note
MedScan is an academic project intended for informational purposes. It is not a substitute for professional medical advice.
