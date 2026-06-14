from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
import random
import os

app = Flask(__name__)
CORS(app)

dashboard_data = {
    "connected_devices": 0,
    "blocked_devices": 0,
    "alerts": 0,
    "files_audited": 0
}

# =========================
# FRONTEND ROUTES
# =========================

FRONTEND_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "frontend")
)

@app.route('/')
def home():
    return send_from_directory(FRONTEND_DIR, 'index.html')

@app.route('/dashboard')
def dashboard_page():
    return send_from_directory(FRONTEND_DIR, 'dashboard.html')

@app.route('/calendar')
def calendar_page():
    return send_from_directory(FRONTEND_DIR, 'calendar.html')

@app.route('/submit')
def submit_page():
    return send_from_directory(FRONTEND_DIR, 'submit.html')

@app.route('/faq')
def faq_page():
    return send_from_directory(FRONTEND_DIR, 'faq.html')

@app.route('/jobs')
def jobs_page():
    return send_from_directory(FRONTEND_DIR, 'jobs.html')

@app.route('/support')
def support_page():
    return send_from_directory(FRONTEND_DIR, 'support.html')

@app.route('/style.css')
def css():
    return send_from_directory(FRONTEND_DIR, 'style.css')

@app.route('/script.js')
def js():
    return send_from_directory(FRONTEND_DIR, 'script.js')


# =========================
# API ROUTES
# =========================

@app.route('/dashboard-data')
def dashboard_data_api():

    dashboard_data["connected_devices"] = random.randint(1, 5)
    dashboard_data["blocked_devices"] = random.randint(0, 3)
    dashboard_data["alerts"] = random.randint(0, 10)
    dashboard_data["files_audited"] = random.randint(0, 100)

    return jsonify(dashboard_data)


@app.route('/logs')
def logs():

    try:
        with open("../logs/usb_logs.txt", "r") as file:
            data = file.readlines()

        return jsonify(data[-20:])

    except Exception:
        return jsonify(["No Logs Found"])


# =========================
# RUN APP
# =========================

if __name__ == '__main__':
    app.run(debug=True)