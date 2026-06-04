import os
from flask import Flask, render_template, request, redirect, url_for, send_from_directory
import pandas as pd
import subprocess
import threading

UPLOAD_FOLDER = "static/uploads"
DETECTED_FOLDER = "static/detected"
LOG_CSV = "outputs/logs/violations.csv"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(DETECTED_FOLDER, exist_ok=True)
os.makedirs("outputs/logs", exist_ok=True)

app = Flask(__name__, static_folder="static", template_folder="templates")
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


# 🔥 FIXED FUNCTION (IMPORTANT)
def run_detection_on_file(filepath):
    print("\n🚀 Running detection on:", filepath)

    filepath = os.path.abspath(filepath)
    ext = filepath.lower().split('.')[-1]

    try:
        if ext in ["jpg", "jpeg", "png"]:
            subprocess.run([
                "python3", "detect.py",
                "--source", filepath,
                "--type", "image"
            ])
        else:
            subprocess.run([
                "python3", "detect.py",
                "--source", filepath,
                "--type", "video"
            ])
    except Exception as e:
        print("❌ Detection Error:", e)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/upload', methods=['POST'])
def upload():
    if 'file' not in request.files:
        return redirect(url_for('index'))

    file = request.files['file']

    if file.filename == '':
        return redirect(url_for('index'))

    save_path = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
    file.save(save_path)

    print("✅ File saved at:", save_path)

    # 🔥 Run detection in background
    thread = threading.Thread(target=run_detection_on_file, args=(save_path,))
    thread.start()

    return redirect(url_for('results'))


@app.route('/results')
def results():
    if os.path.exists(LOG_CSV) and os.path.getsize(LOG_CSV) > 0:
        try:
            df = pd.read_csv(LOG_CSV)
        except:
            df = pd.DataFrame()
    else:
        df = pd.DataFrame()

    if not df.empty:
        counts = {
            "helmet": int(df['helmet_violation'].astype(bool).sum()) if 'helmet_violation' in df.columns else 0,
            "triple": int(df['triple_riding'].astype(bool).sum()) if 'triple_riding' in df.columns else 0,
            "signal": int(df['signal_jumping'].astype(bool).sum()) if 'signal_jumping' in df.columns else 0,
            "overspeed": int(df['overspeeding'].astype(bool).sum()) if 'overspeeding' in df.columns else 0
        }

        table_html = df.tail(200).to_html(classes="table table-striped", index=False)
    else:
        counts = {"helmet": 0, "triple": 0, "signal": 0, "overspeed": 0}
        table_html = "<p>No logs yet.</p>"

    return render_template('results.html', counts=counts, table_html=table_html)


@app.route('/download_log')
def download_log():
    if os.path.exists(LOG_CSV):
        return send_from_directory(
            os.path.dirname(LOG_CSV),
            os.path.basename(LOG_CSV),
            as_attachment=True
        )
    return "No log yet", 404
@app.route('/progress')
def progress():
    import json
    progress_file = "outputs/logs/progress.json"

    if os.path.exists(progress_file):
        with open(progress_file) as f:
            return json.load(f)

    return {"status": "idle", "frame": 0, "total": 0}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)