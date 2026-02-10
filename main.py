import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
import re

# Attempt to import SpaCy
try:
    import spacy
    nlp = spacy.load("en_core_web_sm")
    use_spacy = True
    print("SpaCy loaded successfully.")
except Exception as e:
    use_spacy = False
    print(f"SpaCy not available: {e}. Using NLTK only.")

# Ensure required NLTK data is available (tokenizers and stopwords)
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

# Define a simple knowledge base for responses
responses = {
    "hello": "Hi there! How can I help you?",
    "hi": "Hello! What can I do for you?",
    "hai": "Hello ! nice to meet you , how can i help you ?",
    "how are you": "I'm doing well, thank you! How about you?",
    "what is your name": "I'm an AI chatbot built with NLP.and whats your name ? ",
    "bye": "Goodbye! Have a great day!",
    "thank you": "You're welcome!",
    "default": "I'm sorry, I don't understand that. Can you rephrase?",
    "are you help me": "yes.how can i help you ?",

}

def preprocess(text):
    # Tokenize and remove stopwords
    tokens = word_tokenize(text.lower())
    stop_words = set(stopwords.words('english'))
    tokens = [t for t in tokens if t not in stop_words and t.isalnum()]
    
    if use_spacy:
        # Use SpaCy for lemmatization
        doc = nlp(" ".join(tokens))
        processed = [token.lemma_ for token in doc if token.is_alpha]
    else:
        # Use NLTK tokens
        processed = tokens
    
    return processed

def get_response(user_input):
    processed = preprocess(user_input)
    raw = user_input.lower()

    # Use word-boundary regex matching against the raw input to avoid
    # substring matches (e.g., 'ai' matching inside 'hai').
    for key, response in responses.items():
        if key == "default":
            continue
        pattern = r"\b" + re.escape(key.lower()) + r"\b"
        if re.search(pattern, raw):
            return response

    return responses.get("default", "Sorry, I don't understand.")

if __name__ == "__main__":
    print("Hello! I'm an AI chatbot. How can I help you?")
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() == 'bye':
            print("Chatbot: Goodbye! Have a great day!")
            break
        else:
            response = get_response(user_input)
            print(f"Chatbot: {response}")