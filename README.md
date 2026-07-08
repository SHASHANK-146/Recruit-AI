# Recruit-AI
AI PROJECT 
# 🤖 Recruit AI - AI Powered Resume Screening Platform

Recruit AI is an AI-powered Resume Screening Platform that helps recruiters analyze candidate resumes, calculate ATS (Applicant Tracking System) scores, identify matching and missing skills, and generate AI-powered technical interview questions using a local Large Language Model (Ollama + Llama 3.2).

---

## 🚀 Features

- 📄 Upload PDF Resume
- 📝 Extract Candidate Information
  - Name
  - Email
  - Skills
  - Experience
- 🎯 ATS Score Calculation
- ✅ Matched Skills Detection
- ❌ Missing Skills Detection
- 💡 Resume Recommendation
- 🤖 AI Generated Technical Interview Questions
- ⚡ FastAPI REST APIs
- 🎨 React Frontend

---

## 🛠 Tech Stack

### Frontend
- React.js
- Vite
- Tailwind CSS
- Axios

### Backend
- Python
- FastAPI
- Pydantic
- pdfplumber
- Sentence Transformers
- Scikit-learn
- Ollama
- Llama 3.2

---

## 📂 Project Structure

```
Recruit-AI
│
├── backend
│   ├── app
│   │   ├── services
│   │   ├── uploads
│   │   └── main.py
│   ├── requirements.txt
│   └── .venv
│
├── frontend
│   ├── src
│   │   ├── components
│   │   ├── services
│   │   └── App.jsx
│   ├── package.json
│   └── vite.config.js
│
└── README.md
```

---

# ⚙ Installation

## 1️⃣ Clone Repository

```bash
git clone https://github.com/SHASHANK-146/Recruit-AI.git

cd Recruit-AI
```

---

# 2️⃣ Backend Setup

Go to backend folder

```bash
cd backend
```

Create Virtual Environment

```bash
python -m venv .venv
```

Activate Virtual Environment

### Windows

```bash
.venv\Scripts\activate
```

Install Dependencies

```bash
pip install -r requirements.txt
```

Run FastAPI

```bash
uvicorn app.main:app --reload
```

Backend will run at

```
http://127.0.0.1:8000
```

Swagger Documentation

```
http://127.0.0.1:8000/docs
```

---

# 3️⃣ Frontend Setup

Open another terminal

```bash
cd frontend
```

Install Packages

```bash
npm install
```

Run React

```bash
npm run dev
```

Frontend will run at

```
http://localhost:5173
```

---

# 🤖 Ollama Setup

Download Ollama

https://ollama.com/download

Download Llama 3.2 Model

```bash
ollama pull llama3.2
```

Verify

```bash
ollama list
```

Run Ollama (if not already running)

```bash
ollama serve
```

---

# 🧪 Sample Workflow

1. Upload Resume (PDF)
2. Enter Job Description
3. Click **Analyze Resume**
4. View
   - ATS Score
   - Matched Skills
   - Missing Skills
   - Recommendation
5. Generate AI Interview Questions

---

# 📸 Screenshots

### Home Page

(Add Screenshot Here)

### ATS Result

(Add Screenshot Here)

### AI Interview Questions

(Add Screenshot Here)

---

# 📌 API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | / | Home |
| POST | /resume/upload | Upload Resume |
| POST | /ats/score | Calculate ATS Score |
| POST | /interview/questions | Generate Interview Questions |
| GET | /docs | Swagger API |

---

# 🔮 Future Enhancements

- Resume Ranking
- Candidate Dashboard
- Recruiter Dashboard
- Job Recommendation
- Email Notifications
- Authentication
- MongoDB Integration
- Cloud Deployment
- Multi Resume Comparison
- AI Resume Improvement Suggestions

---

# 👨‍💻 Author

**Shashank M**

Artificial Intelligence & Data Science Engineer

GitHub:

https://github.com/SHASHANK-146

LinkedIn:

(Add Your LinkedIn Profile)

---

# ⭐ Support

If you like this project, don't forget to ⭐ Star the repository.
