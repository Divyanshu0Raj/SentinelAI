 # 🛰️ SentinelAI

<p align="center">

<img src="https://img.shields.io/badge/Python-3.12-blue?style=for-the-badge&logo=python">
<img src="https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi">
<img src="https://img.shields.io/badge/Streamlit-Frontend-FF4B4B?style=for-the-badge&logo=streamlit">
<img src="https://img.shields.io/badge/Google-Gemini_Vision-4285F4?style=for-the-badge&logo=google">
<img src="https://img.shields.io/badge/scikit--learn-Random_Forest-F7931E?style=for-the-badge&logo=scikitlearn">
<img src="https://img.shields.io/badge/License-MIT-success?style=for-the-badge">

</p>

<p align="center">

### 🚨 AI Powered Disaster Assessment Platform

Upload an image and receive an AI-generated disaster assessment using **Gemini Vision**, **Machine Learning**, and **FastAPI**.

</p>

---

# 📖 Overview

SentinelAI is an AI-powered disaster assessment application that analyzes uploaded images and predicts disaster severity.

The system combines:

- 🧠 Google Gemini Vision
- 🤖 Machine Learning (Random Forest)
- ⚡ FastAPI Backend
- 🎨 Streamlit Dashboard

to automatically detect disaster-related features and estimate overall disaster severity.

---

# ✨ Features

- 📤 Upload disaster images
- 👀 AI-powered image understanding
- 🔥 Detect multiple disaster indicators
- 📊 Disaster severity prediction
- 📈 Confidence score
- 📝 AI-generated assessment summary
- 📄 Download assessment report
- 🎨 Modern dark dashboard
- ⚡ FastAPI REST API
- 🧩 Modular backend architecture

---

# 🧠 AI Workflow

```text
                Image Upload
                      │
                      ▼
             Image Preprocessing
                      │
                      ▼
             Gemini Vision API
                      │
                      ▼
         Disaster Feature Extraction
                      │
                      ▼
          Random Forest Classifier
                      │
                      ▼
         Severity + Confidence Score
                      │
                      ▼
          Streamlit Dashboard
```

---

# 🛠️ Tech Stack

| Category | Technology |
|----------|------------|
| Language | Python 3.12 |
| Backend | FastAPI |
| Frontend | Streamlit |
| Vision AI | Google Gemini Vision |
| Machine Learning | Scikit-Learn |
| Model | Random Forest |
| Image Processing | Pillow |
| API Testing | Requests |
| Dataset | CSV |
| Serialization | Joblib |

---

# 📂 Project Structure

```text
SentinelAI/

│
├── backend/
│   ├── services/
│   │   ├── feature_service.py
│   │   ├── image_service.py
│   │   ├── ml_service.py
│   │   └── vision_service.py
│   │
│   ├── models/
│   │   └── severity_pipeline.pkl
│   │
│   ├── config.py
│   ├── main.py
│   └── .env
│
├── frontend/
│   └── app.py
│
├── training/
│   ├── generate_dataset.py
│   └── train_model.py
│
├── datasets/
│   └── disaster_dataset.csv
│
├── uploads/
│
├── requirements.txt
│
└── README.md
```

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/SentinelAI.git
```

Go inside the project

```bash
cd SentinelAI
```

Create virtual environment

```bash
python -m venv venv
```

Activate environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file inside the **backend** folder.

```env
GOOGLE_API_KEY=YOUR_GEMINI_API_KEY
```

---

# ▶️ Run Backend

```bash
cd backend

uvicorn main:app --reload
```

Backend runs at

```
http://127.0.0.1:8000
```

---

# ▶️ Run Frontend

```bash
cd frontend

streamlit run app.py
```

Frontend runs at

```
http://localhost:8501
```

---

# 📊 API Response Example

```json
{
  "vision_result": {
    "fire": {
      "detected": false,
      "confidence": 0.01
    },
    "people": {
      "detected": true,
      "confidence": 0.98
    },
    "summary": "A person stands on a balcony overlooking a futuristic city."
  },
  "prediction": {
    "severity": "Low",
    "confidence": 0.74
  }
}
```


# 🎯 Future Improvements

- 🌍 Satellite image support
- 🛰️ Drone image analysis
- 📍 Disaster location mapping
- 🗺️ GIS integration
- 🧠 Deep Learning models
- ☁️ Cloud deployment
- 🐳 Docker support
- 🔄 CI/CD pipeline
- 📱 Mobile application
- 📊 Analysis history
- 👥 User authentication

---

# 📚 Learning Objectives

This project demonstrates practical implementation of:

- Computer Vision
- Prompt Engineering
- Vision Language Models
- Machine Learning
- Model Serving
- REST APIs
- Backend Development
- Frontend Development
- AI Application Development

---

# 🤝 Contributing

Contributions are welcome.

1. Fork the repository.
2. Create a new feature branch.
3. Commit your changes.
4. Push the branch.
5. Open a Pull Request.

---

# 📄 License

This project is licensed under the MIT License.

---

# 👨‍💻 Author

**Divyanshu Singh Nathawat**

🎓 BCA (Artificial Intelligence & Data Science)

💡 Passionate about AI Engineering, Machine Learning, LLMs, Computer Vision, and MLOps.

---

<p align="center">

⭐ If you found this project helpful, consider giving it a star!

Made with ❤️ using Python, FastAPI, Streamlit and Gemini Vision.

</p>