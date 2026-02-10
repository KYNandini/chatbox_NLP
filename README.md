# AI Chatbot with NLP

This is a simple AI chatbot built using Natural Language Processing (NLP) libraries NLTK and SpaCy. The chatbot can answer basic user queries through keyword matching and text preprocessing.

## Features

- Text tokenization and stopword removal using NLTK
- Lemmatization using SpaCy (if available)
- Rule-based response system
- Interactive chat interface

## Requirements

- Python 3.6+
- NLTK
- SpaCy (optional, with en_core_web_sm model)

## Installation

1. Clone or download the project.
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Download NLTK data (if not already):
   ```
   python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords')"
   ```
4. (Optional) Download SpaCy model:
   ```
   python -m spacy download en_core_web_sm
   ```

## Usage

````markdown
# AI Chatbot with NLP

This is a simple AI chatbot built using Natural Language Processing (NLP) libraries NLTK and SpaCy. The chatbot can answer basic user queries through keyword matching and text preprocessing.

## Features

- Text tokenization and stopword removal using NLTK
- Lemmatization using SpaCy (if available)
- Rule-based response system
- Interactive chat interface
- Streamlit-based dashboard for easy chatting

## Requirements

- Python 3.8+
- NLTK
- SpaCy (optional, with en_core_web_sm model)
- Streamlit (for dashboard)
- (Optional) Transformers and torch for an offline local LLM: `transformers`, `torch`

## Installation

1. Clone or download the project.
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Download NLTK data (if not already):
   ```
   python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords')"
   ```
4. (Optional) Download SpaCy model:
   ```
   python -m spacy download en_core_web_sm
   ```

## Usage

### Run the Streamlit chat dashboard (recommended):
```
streamlit run chat_dashboard.py
```

The dashboard provides a sidebar to optionally enter an OpenAI API key to use GPT models.

Offline advanced replies (no API key):
- You can enable an optional local LLM in the sidebar. This attempts to load a small Hugging Face model such as `distilgpt2` to produce richer replies locally.
- Note: the local LLM requires `transformers` and `torch` and will download the model weights on first run. It will run on CPU by default and may be slow or resource-heavy on some machines.
- If `transformers` or the model fails to load, the dashboard falls back to a lightweight rule-based responder.

### Run the original CLI chatbot:
```
python main.py
```

## Note

SpaCy may have compatibility issues with some Python versions. If SpaCy fails to load, the chatbot will use NLTK only.
````