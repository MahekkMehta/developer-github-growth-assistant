# 🚀 Developer GitHub Growth Assistant

AI-powered GitHub profile analyzer that helps developers understand their strengths, discover missing skills, evaluate portfolio quality, and receive personalized growth recommendations.

---

## ✨ Features

### 👨‍💻 GitHub Profile Analysis
- Fetch developer profile data
- Analyze repositories
- Repository statistics
- Language breakdown

### 📈 Growth Analytics
- Growth score generation
- Top skills extraction
- Portfolio evaluation
- Activity insights

### 🧠 AI Career Coach
- Personalized feedback
- Career suggestions
- Improvement roadmap
- Skill recommendations

### 🏆 Portfolio Evaluation
- Portfolio score
- README quality score
- Resume strength analysis

### 📄 Report Generation
- Auto-generated PDF report
- Downloadable insights

### 💾 Data Persistence
- Store analysis history
- SQLite integration

---

# 🖼️ Screenshots

## Dashboard


![alt text](image.png)

## AI Career Coach


![alt text](image-1.png)

![alt text](image-2.png)

## Repository Analysis

![alt text](image-4.png)

![alt text](image-3.png)

# 🏗️ Architecture

```
User
↓

Streamlit UI
↓

FastAPI Backend
↓

GitHub API
↓

Analytics Engine
↓

AI Recommendation Engine
↓

SQLite
```

---

# 🧰 Tech Stack

## Frontend
- Streamlit

## Backend
- FastAPI
- Python

## AI
- Groq API / Ollama

## Data
- Pandas
- NumPy

## Recommendation Engine
- Sentence Transformers

## Database
- SQLite

## Visualization
- Plotly

## Deployment
- Streamlit Cloud
- Render

---
## API KEYS
GITHUB_TOKEN=your_github_token

GROQ_API_KEY=your_groq_key

# 📁 Project Structure

```bash
github-assistant/

├── frontend/
│   └── app.py

├── backend/
│   ├── main.py
│   ├── analyzer.py
│   ├── github_fetch.py
│   ├── recommender.py
│   ├── llm_engine.py
│   ├── database.py
│   ├── commit_analyzer.py
│   ├── resume_score.py
│   ├── pdf_export.py
│   └── readme_analyzer.py

├── models/

├── data/

├── requirements.txt

├── README.md

└── .env
```

---

# ⚙️ Installation


## Open Project

```bash
cd github-assistant
```

---

## Install

```bash
pip install -r requirements.txt
```

---

# 🔐 Environment Variables

Create:

```text
.env
```

Add:

```env
GITHUB_TOKEN=your_token_here

GROQ_API_KEY=your_key_here
```

---

# ▶️ Run Backend

```bash
uvicorn main:app --reload
```

Backend:

```text
http://127.0.0.1:8000
```

---

# ▶️ Run Frontend

```bash
streamlit run app.py
```

Frontend:

```text
http://localhost:8501
```

---

# 📊 Example Output

```json
{
 "growth_score":95,

 "top_skills":[
   "Python",
   "FastAPI",
   "AI"
 ],

 "portfolio_score":91
}
```

---

# 🚀 Future Improvements

- Live GitHub charts
- Commit heatmaps
- Resume upload
- Team analysis
- AI interview preparation

---

# 🧪 Challenges Solved

✔ GitHub API integration

✔ AI recommendation generation

✔ Database persistence

✔ Dashboard visualization

✔ Portfolio scoring

✔ Report export

---

# 👩‍💻 Author

MAHEK

Built using Python + AI + Data Analytics

---

# ⭐ Support

If you like this project:

⭐ Star this repository

🍴 Fork it

🧠 Contribute
