# 🚦 AI Traffic Violation Detection System

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Flask](https://img.shields.io/badge/Flask-Web%20Framework-green)
![YOLOv8](https://img.shields.io/badge/YOLOv8-Object%20Detection-red)
![Status](https://img.shields.io/badge/Project-Completed-brightgreen)

---

## 📌 Overview

This project presents an **AI-powered Traffic Violation Detection System** that automatically analyzes video footage to detect traffic rule violations and extract license plate information.

It combines **deep learning (YOLOv8)** with **OCR techniques** to build a scalable and real-time capable intelligent traffic monitoring system.

---

## 🚀 Features

* 🚗 Vehicle detection using YOLOv8
* 🚦 Traffic violation detection (red light, helmet detection)
* 🔢 License plate detection
* 🧠 OCR-based number plate recognition
* 📹 Video upload & processing
* 📊 Structured output generation (CSV / database)
* ⚡ Scalable for real-time applications

---

## 🛠️ Tech Stack

### Backend

* Python
* Flask

### AI & Computer Vision

* YOLOv8 (Ultralytics)
* OpenCV
* EasyOCR / Tesseract OCR

### Frontend

* HTML
* CSS

### Data Storage

* CSV / SQLite

---

## 📂 Project Structure

```bash
AI-Traffic-Violation-Detection-System/
│
├── app.py
├── detect.py
├── ocr.py
├── requirements.txt
├── README.md
│
├── models/
├── static/
├── outputs/
├── logs/
├── templates/
└── .gitignore
```

---

## ⚙️ Installation

```bash
git clone https://github.com/gunatejakp/AI-Traffic-Violation-Detection-System.git
cd AI-Traffic-Violation-Detection-System
pip install -r requirements.txt
```

---

## ▶️ Usage

### Run Detection Script

```bash
python detect.py --source static/uploads/video.mp4
```

### Run Web Application

```bash
python app.py
```

👉 Open in browser:
http://127.0.0.1:5000/

---

## 🔄 Workflow

1. Upload video input
2. Detect vehicles using YOLOv8
3. Identify traffic violations
4. Extract license plate regions
5. Perform OCR recognition
6. Store structured results
7. Display output via web interface

---

## 📊 Output

* Annotated video with detected violations
* CSV file containing:

  * Vehicle type
  * Violation type
  * License plate number
  * Timestamp

---

## 🎯 Future Enhancements

* 🚔 Integration with law enforcement systems
* 📡 Real-time CCTV processing
* ☁️ Cloud deployment (AWS / GCP)
* 📱 Mobile app integration
* 📈 Advanced analytics dashboard

---

## 📸 Demo (Recommended)

👉 Add a demo video or screenshots here to showcase the system

---

## 👨‍💻 Author

**Guna Teja Kudurupaka**
M.Tech Software Engineering, VIT

---

## 📄 License

This project is intended for **academic and research purposes**.
