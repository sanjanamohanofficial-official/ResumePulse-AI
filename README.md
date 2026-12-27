# 🚀 ResumePulse AI – AI-Powered Resume Analyzer

ResumePulse AI is a full-stack web application designed to help jobseekers analyse, evaluate and improve their resumes. It provides ATS compatibility analysis, skill detection, resume scoring and job description matching to help users identify areas for improvement.

## 🌐 Live Demo

**[Try ResumePulse AI](https://sanjanamohanofficial-official.github.io/ResumePulse-AI/)**

## ✨ Features

- **Resume Upload:** Upload resumes in PDF and DOCX formats.
- **ATS Resume Scoring:** Evaluate resumes based on important categories.
- **Skills Detection:** Automatically identify skills from uploaded resumes.
- **Score Breakdown:** View resume performance across different categories.
- **ATS Compatibility Checker:** Check essential resume elements and identify issues.
- **Smart Improvement Suggestions:** Receive actionable recommendations to improve your resume.
- **Resume Tracker:** Compare previous and latest resume analyses.
- **Job Description Matcher:** Compare resume skills with job requirements and identify missing skills.
- **ATS Report:** Generate and download a resume analysis report.

## 🛠️ Tech Stack

**Frontend**
- React.js
- Vite
- JavaScript
- CSS

**Backend**
- Python
- Django
- Django REST Framework

**Libraries & Tools**
- PyMuPDF
- python-docx
- jsPDF
- Git & GitHub

## 📸 Application Screenshots

### 1. Main Dashboard
![ResumePulse AI Dashboard](screenshots/dashboard.png)

### 2. Resume Score Breakdown
![Resume Score Breakdown](screenshots/score-breakdown.png)

### 3. ATS Analysis
![ATS Analysis](screenshots/ats-analysis.png)

### 4. Resume Progress Tracker
![Resume Tracker](screenshots/tracker.png)

### 5. Downloadable ATS Report
![ATS Report](screenshots/ats-report.png)

## ⚙️ Run Locally

### Prerequisites
- Python
- Node.js and npm
- Git

### 1. Clone the repository

```bash
git clone https://github.com/sanjanamohanofficial-official/ResumePulse-AI.git
cd ResumePulse-AI
```

### 2. Set up the backend

```bash
cd backend
python -m venv venv
```

Activate the virtual environment:

**Windows:**
```bash
venv\Scripts\activate
```

Install dependencies and run Django:

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

### 3. Set up the frontend

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Open the local development URL displayed in your terminal.

**Note:** The frontend API configuration must point to your running backend.

## 🎯 Project Goal

The goal of ResumePulse AI is to make resume evaluation more accessible by helping jobseekers understand their resume strengths, identify skill gaps and receive practical improvement suggestions.

## 👩‍💻 Developer

**Sanjana M**

BTech Computer Science and Engineering

## 🔗 Project Links

- **Live Demo:** https://sanjanamohanofficial-official.github.io/ResumePulse-AI/
- **GitHub Repository:** https://github.com/sanjanamohanofficial-official/ResumePulse-AI

---

⭐ If you find this project interesting, consider giving the repository a star!