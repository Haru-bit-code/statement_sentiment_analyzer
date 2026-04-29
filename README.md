# 😊 Sentiment Analysis Dashboard

[![Python Version](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28%2B-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Transformers](https://img.shields.io/badge/HuggingFace-Transformers-FFD21E?logo=huggingface&logoColor=black)](https://huggingface.co/docs/transformers/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

A clean, interactive web application built with **Streamlit** that analyzes the emotional tone of text in real-time. Powered by a pre-trained **DistilBERT** model from Hugging Face, it classifies statements as **Positive** or **Negative** with confidence scoring.

![Dashboard Preview](docs/screenshot.png) *(Replace with your own screenshot)*

---

## ✨ Features

- 🔍 **Instant Sentiment Classification**: Detects `POSITIVE` or `NEGATIVE` sentiment with a single click
- 📊 **Confidence Visualization**: Displays prediction score as a metric and progress bar
- ⚡ **Efficient Caching**: Uses `@st.cache_resource` to load the model once and reuse across sessions
- 🧩 **Modular Architecture**: Clean separation of UI, logic, configuration, and model loading
- 📝 **Built-in Examples**: Collapsible section with ready-to-test positive & negative prompts
- ⚙️ **Centralized Config**: Easily tweak page settings, model paths, and UI themes in `config.py`

---

## 🛠️ Tech Stack

| Component       | Library/Tool                          |
|-----------------|---------------------------------------|
| Frontend/UI     | [Streamlit](https://streamlit.io/)    |
| NLP Model       | [Hugging Face Transformers](https://huggingface.co/) |
| Base Model      | `distilbert-base-uncased-finetuned-sst-2-english` |
| ML Framework    | [PyTorch](https://pytorch.org/)       |

---

## 🚀 Quick Start

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/sentiment-analysis-dashboard.git
cd sentiment-analysis-dashboard
```

### 2. Set Up Virtual Environment (Recommended)
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```
> 💡 **Note**: The first run will download ~250MB of model weights. Ensure you have an internet connection.

### 4. Run the App
```bash
streamlit run app.py
```
The dashboard will open automatically in your browser at `http://localhost:8501`.

---

## 📁 Project Structure

```
sentiment-analysis-dashboard/
├── app.py               # Main entry point & app layout
├── config.py            # Centralized configuration (UI, model, colors)
├── model_loader.py      # Hugging Face pipeline with Streamlit caching
├── ui_components.py     # Reusable UI blocks (header, input, results, examples)
├── requirements.txt     # Python dependencies
└── README.md            # Project documentation
```

---

## ⚙️ Configuration

All customizable settings are centralized in `config.py`:

| Parameter         | Description                                  | Default Value                                  |
|-------------------|----------------------------------------------|------------------------------------------------|
| `PAGE_TITLE`      | Browser tab title                            | `"Sentiment Analysis Dashboard"`               |
| `MODEL_NAME`      | Hugging Face model identifier                | `"distilbert-base-uncased-finetuned-sst-2-english"` |
| `POSITIVE_EMOJI`  | Emoji shown for positive results             | `"✅"`                                         |
| `NEGATIVE_EMOJI`  | Emoji shown for negative results             | `"❌"`                                         |
| `APP_DESCRIPTION` | Markdown shown below the title               | Custom prompt                                  |

To use a different model, simply change `MODEL_NAME` in `config.py` to any compatible Hugging Face sentiment model (e.g., `cardiffnlp/twitter-roberta-base-sentiment-latest`).

---

## 🤖 How It Works

1. **Model Loading**: `model_loader.py` uses `transformers.pipeline("sentiment-analysis")` wrapped in `@st.cache_resource` to prevent reloading on every UI interaction.
2. **Inference**: When you click **Analyze Sentiment**, the pipeline tokenizes your input, runs it through DistilBERT, and returns `{'label': 'POSITIVE/NEGATIVE', 'score': 0.0-1.0}`.
3. **UI Rendering**: `ui_components.py` maps the label to colors/emojis, displays a confidence metric, and renders a progress bar for visual clarity.

---

## 🌐 Deploy to Streamlit Community Cloud (Free)

1. Push your code to a public GitHub repository
2. Go to [share.streamlit.io](https://share.streamlit.io/)
3. Click **New App**, select your repo, branch, and set main file to `app.py`
4. Click **Deploy** 🚀

---

## 🤝 Contributing

Contributions are welcome! To get started:
1. Fork the repository
2. Create a feature branch: `git checkout -b feat/your-improvement`
3. Commit changes: `git commit -m "feat: add your feature"`
4. Push & open a Pull Request

Please follow standard Python formatting (`black`, `isort`) and ensure UI components remain modular.

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).

---

## 🙏 Acknowledgments

- 🤗 [Hugging Face](https://huggingface.co/) for open-source transformer models & datasets
- 📊 [SST-2 Dataset](https://nlp.stanford.edu/sentiment/) used to fine-tune the base DistilBERT model
- 💧 [Streamlit](https://streamlit.io/) for rapid, beautiful UI prototyping
- Open-source ML community for benchmarks & best practices

---
