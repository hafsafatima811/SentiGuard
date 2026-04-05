# 💬 Comments Toxicity Detection

A machine learning project that detects toxic comments using NLP techniques and deep learning. Built with TensorFlow/Keras and served via a Gradio web interface.

---

## 📌 Overview

This project classifies user-generated comments into toxic categories using natural language processing. It leverages pre-trained GloVe embeddings and a deep learning model to identify harmful content in online discussions.

---

## 🚀 Features

- Detects toxic, abusive, or harmful comments
- NLP preprocessing with NLTK, spaCy, and TextBlob
- Deep learning model using TensorFlow & Keras
- Interactive web UI powered by Gradio
- Supports batch predictions via pandas DataFrames

---

## 🛠️ Tech Stack

| Library | Purpose |
|---|---|
| TensorFlow / Keras | Deep learning model |
| Gradio | Web interface |
| NLTK / spaCy / TextBlob | NLP preprocessing |
| scikit-learn | Evaluation metrics |
| pandas / numpy | Data handling |
| matplotlib | Visualization |

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/baishalidutta/Comments-Toxicity-Detection.git
cd Comments-Toxicity-Detection
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Download NLP models

```bash
python -m nltk.downloader all
python -m spacy download en_core_web_sm
```

---

## 📁 Project Structure

```
Comments-Toxicity-Detection/
│
├── src/
│   └── templates/          # Jinja2 templates for UI
├── data/                   # Dataset CSV files (not tracked by git)
├── model/
│   └── glove/              # GloVe embeddings (not tracked by git)
│
├── requirements.txt        # Python dependencies
├── .gitignore              # Files excluded from git
├── LICENSE                 # Apache 2.0 License
├── CODE_OF_CONDUCT.md      # Community guidelines
├── CONTRIBUTING.md         # Contribution guide
└── README.md               # This file
```

---

## 🧪 Usage

```bash
python src/app.py
```

Then open your browser and go to the Gradio local URL shown in the terminal (usually `http://localhost:7860`).

---

## 🤝 Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) before submitting a pull request.

---

## 📜 License

This project is licensed under the [Apache License 2.0](LICENSE).

---

## 📄 Code of Conduct

Please follow our [Code of Conduct](CODE_OF_CONDUCT.md) when participating in this project.
