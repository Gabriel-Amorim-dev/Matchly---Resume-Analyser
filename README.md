# ⚡ Matchly

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.x-red)
![Groq](https://img.shields.io/badge/LLM-Groq-orange)
![License](https://img.shields.io/badge/License-MIT-green)

> **AI-powered resume intelligence built with Streamlit and Groq.**

Matchly analyzes a resume against a job description, calculates a compatibility score, identifies matching and missing skills, and provides AI-generated recommendations to improve the resume for the target position.

Built as a modern Streamlit application with a modular architecture that separates the UI, business logic, and AI services.

---

## ✨ Features

- 🎯 **Resume Match Score**
  - Calculates semantic similarity between the resume and job description using TF-IDF.

- 🤖 **AI Resume Analysis**
  - Evaluates strengths and weaknesses.
  - Identifies matched skills.
  - Detects missing keywords.

- ✍️ **Resume Enhancement**
  - Generates a tailored professional summary.
  - Rewrites resume bullet points.
  - Provides actionable improvement suggestions.

- 🎨 **Modern Interface**
  - Responsive Streamlit UI
  - Custom CSS theme
  - Interactive score visualization

---

## 📷 Demo

> ![Matchly Demo](assets/Matchly.png)

> [Demo Link](https://matchly---resume-analyser.streamlit.app/) 

---

## 🛠 Tech Stack

| Technology | Purpose |
|------------|---------|
| Streamlit | Frontend |
| Groq API | LLM Resume Analysis |
| Python | Backend |
| scikit-learn | TF-IDF Match Score |
| CSS | Custom UI Styling |

---

## 🏗 Architecture

```
User
   │
   ▼
Streamlit UI
   │
   ▼
Resume Service
   │
   ▼
Groq Analyzer
   │
   ▼
Structured Resume Analysis
```

The application follows a layered architecture:

- **Presentation Layer** – Streamlit UI
- **Service Layer** – Business logic
- **AI Layer** – Groq-powered analysis
- **Model Layer** – Structured analysis objects

This separation keeps the frontend independent from the AI implementation, making the project easier to maintain and extend.

---

## 📁 Project Structure

```text
matchly/
│
├── app.py                  # Streamlit entry point
├── analyzer.py             # AI + TF-IDF analysis
├── config.py               # Global configuration
│
├── components/             # UI components
│   ├── hero.py
│   ├── inputs.py
│   ├── score.py
│   ├── cards.py
│   ├── suggestions.py
│   └── results.py
│
├── services/
│   └── resume_service.py
│
├── models/
│   └── analysis.py
│
├── styles/
│   ├── loader.py
│   └── style.css
│
└── requirements.txt
```

---

## 🚀 Getting Started

### Clone the repository

```bash
git clone https://github.com/<username>/matchly.git

cd matchly
```

### Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Windows**

```bash
.venv\Scripts\activate
```

**macOS / Linux**

```bash
source .venv/bin/activate
```

---

### Install dependencies

```bash
pip install -r requirements.txt
```

---

### Configure your API key

Create a `.env` file:

```env
GROQ_API_KEY=your_api_key
```

---

### Run locally

```bash
streamlit run app.py
```

The application will be available at:

```
http://localhost:8501
```

---


## 📈 Roadmap

- [ ] Resume PDF upload
- [ ] ATS compatibility analysis
- [ ] Export analysis as PDF
- [ ] Multiple resume comparison
- [ ] Resume history
- [ ] Authentication
- [ ] Multi-language support

---

## 📚 What I Learned

This project was built to explore:

- Modular Streamlit architecture
- Service-oriented application design
- Integration with Large Language Models
- Prompt engineering
- Resume analysis using NLP
- Clean UI design with custom CSS

---

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome.

Feel free to fork the repository and submit a pull request.

---

## 📄 License

This project is licensed under the MIT License.
