# 🎯 AI Resume Screener Pro

A premium, glassmorphic Machine Learning–based screening system that automatically scores and ranks resumes against job descriptions with advanced skill-gap analysis and semantic matching.

---

## ✨ Key Features

- **💎 Glassmorphic Dashboard**: State-of-the-art UI with semi-transparent elements, background blur, and smooth animations powered by Streamlit.
- **🧠 Synonym-Aware Logic**: Intelligent skill extraction using **Spacy** that recognizes variations like "AI" vs "Artificial Intelligence" and "ML" vs "Machine Learning".
- **📊 Interactive Analytics**: Real-time **Plotly** visualizations for candidate comparison and profile breakdowns.
- **📥 Multi-Format Support**: Dedicated tab for bulk-uploading **PDF** and **JSON** resumes directly from the interface.
- **💡 Dual-Source Analysis**: Seamlessly analyze both uploaded candidates and built-in demo profiles simultaneously.
- **⚡ Fast-Track Processing**: Optimized pipeline with progress tracking and celebratory match notifications.

---

## 🛠️ Tech Stack

| Component | Technology |
| :--- | :--- |
| **Frontend** | Streamlit (Custom Glassmorphism) |
| **NLP Engine** | Spacy (`en_core_web_sm`) |
| **ML Ranking** | Scikit-learn (TF-IDF + Cosine Similarity) |
| **Visuals** | Plotly Express |
| **Data Handling** | Pandas & Python-JSON |

---

## 🧠 How It Works

### 1. Skill Extraction (`skill_extractor.py`)
Utilizes a **Spacy PhraseMatcher** combined with a custom synonym map. It doesn't just look for exact words; it understands domain-specific terminology (e.g., mapping "Node.js" to "Node").

### 2. Semantic Ranking (`ranker.py`)
Uses **TF-IDF Vectorization** to convert resumes and job descriptions into numerical vectors. The final "Match Score" is calculated using **Cosine Similarity**, ensuring that the context and importance of words are prioritized over simple keyword counting.

---

## 📁 Project Structure

- `app.py`: The premium Streamlit dashboard and Uploader.
- `main.py`: CLI entry point for rapid automated screening.
- `skill_extractor.py`: Robust, synonym-aware NLP engine.
- `preprocessing.py`: Multi-stage text cleaning and normalization.
- `ranker.py`: ML-based ranking engine.
- `utils.py`: PDF text extraction and helper functions.
- `data/`: Sample dataset for instant demonstration.

---

## 🚀 Setup & Installation (Windows)

### 1. Create Virtual Environment
```powershell
python -m venv venv
.\venv\Scripts\activate
```

### 2. Install Dependencies
```powershell
pip install -r requirements.txt
```

### 3. Download NLP Model
```powershell
python -m spacy download en_core_web_sm
```

---

## 📊 Usage

### Interactive Dashboard (Recommended)
Launch the premium hiring experience:
```powershell
streamlit run app.py
```

### CLI Mode
Run a quick screening in the terminal:
```powershell
python main.py
```

---

## 🤝 Contributing
Feel free to fork this repository and submit pull requests. For major changes, please open an issue first to discuss what you would like to change.

## 📄 License
[MIT](https://choosealicense.com/licenses/mit/)
