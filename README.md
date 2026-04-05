# 💬 SentiGuard — Comment Sentiment & Toxicity Detection

A web-based application that detects positive, negative, and mixed sentiment in comments using NLP techniques. Built with Flask, Detoxify, and TextBlob.

---

## 📌 Overview

SentiGuard classifies user-generated comments into positive or negative categories using natural language processing. It uses the Detoxify model for toxicity detection and TextBlob for positive sentiment analysis. Mixed comments containing both positive and negative parts are handled intelligently by splitting sentences on connector words like but, however, although, yet, and nevertheless.

---

## 🚀 Features

- Detects **positive comments** — Praising, Supportive, Constructive, Neutral
- Detects **negative/toxic comments** — Toxic, Severe Toxic, Insult, Threat, Obscene, Identity Hate
- Handles **mixed comments** — shows both positive and negative sections side by side
- Real-time percentage scores for each category
- Interactive web UI powered by Flask
- Color coded results — green for positive, red for negative
- Smart sentence splitting for mixed comment detection
- Pre-trained models — no model training required

---

## 🛠️ Tech Stack

| Library | Purpose |
|---|---|
| Flask | Web framework |
| Detoxify | BERT-based toxicity detection model |
| TextBlob | Positive sentiment analysis |
| NLTK | NLP preprocessing |
| Python 3.7+ | Core programming language |
| HTML5 / CSS3 | Frontend UI |
| Jinja2 | Flask templating engine |

---

## ⚙️ Installation

### 1. Go to your project folder
```bash
cd your-project-folder
```

### 2. Install dependencies
```bash
pip install flask detoxify textblob
```

### 3. Download TextBlob corpora
```bash
python -m textblob.download_corpora
```

---

## 📁 Project Structure
SentiGuard/
│
├── Comments-Toxicity-Detection/
│   ├── source/
│   │   ├── config.py
│   │   ├── data_cleaning.py
│   │   ├── data_preprocessing.py
│   │   ├── model_evaluation.py
│   │   └── model_training.py
│   ├── model/
│   │   ├── comments_toxicity.h5
│   │   └── tokenizer.pickle
│   ├── notebook/
│   │   ├── EDA.ipynb
│   │   └── comments_toxicity_detection.ipynb
│   ├── plots/
│   │   ├── accuracy.jpeg
│   │   └── loss.jpeg
│   └── webapp/
│       └── web_app.py
│
├── requirements.txt
├── .gitignore
├── LICENSE
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
└── README.md

---

## 🧪 Usage
```bash
python web_app.py
```

Then open your browser and go to:
http://localhost:5000

---

## 🎯 How It Works

**Step 1 — User enters a comment**
The user types any comment in the text box and clicks Analyze.

**Step 2 — Two models run simultaneously**
- Detoxify model analyzes the comment for toxic content and returns probability scores for 6 toxic categories
- TextBlob analyzes the comment for positive sentiment and returns a polarity score

**Step 3 — Sentence splitting for mixed comments**
The comment is split on connector words like but, however, although, yet, though, and nevertheless. Each part is checked independently for positive or negative sentiment.

**Step 4 — Decision logic**
- Positive comment → Shows only green section
- Negative comment → Shows only red section
- Mixed comment → Shows both sections side by side

**Step 5 — Results displayed**
Color coded percentage bars show the score for each category clearly and visually.

---

## 📊 Categories Detected

### ✅ Positive Categories (Green)
| Category | Description |
|---|---|
| Praising | Compliments or admires someone or something |
| Supportive | Encourages or shows empathy |
| Constructive | Offers helpful feedback or suggestions |
| Neutral | No strong emotional charge |

### ❌ Negative Categories (Red)
| Category | Description |
|---|---|
| Toxicity | General harmful or rude language |
| Severe Toxicity | Extremely harmful language |
| Insult | Direct personal attacks or derogatory language |
| Threat | Language implying physical or emotional harm |
| Obscene | Vulgar or sexually explicit language |
| Identity Hate | Language targeting race, religion, gender, or ethnicity |

---

## 💬 Example Comments

### ✅ Positive
- You are doing an amazing job, keep it up!
- Thank you so much, this really helped me!
- Great work, I am really proud of you!

### ❌ Negative
- You are so stupid and worthless, I hate you!
- I will hurt you if you do not stop!
- You are a complete loser, just shut up!

### 🔀 Mixed
- I like your work but you are really annoying!
- Great job today however I hate you as a person!
- Amazing content although the author is a complete idiot!

---

## 🤝 Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) before submitting a pull request.

---

## 📜 License

This project is licensed under the [Apache License 2.0](LICENSE).

---

## 👩‍💻 Author

**Hafsa Fatima**
- GitHub: [@hafsafatima811](https://github.com/hafsafatima811)
- Email: hafsafatima811@gmail.com

---

## 📄 Code of Conduct

Please follow our [Code of Conduct](CODE_OF_CONDUCT.md) when participating in this project.
