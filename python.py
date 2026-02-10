

import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
import nltk
from nltk.tokenize import word_tokenize

# Download NLTK data (only first time)
nltk.download('punkt')

# Load pre-trained chatbot model (DialoGPT)
MODEL_NAME = "microsoft/DialoGPT-medium"

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForCausalLM.from_pretrained(MODEL_NAME)

# Chat history
chat_history_ids = None


def preprocess(text):
    """Tokenize input text"""
    tokens = word_tokenize(text.lower())
    return " ".join(tokens)


def chatbot_response(user_input):
    global chat_history_ids

    # Preprocess input
    user_input = preprocess(user_input)

    # Encode user input
    new_input_ids = tokenizer.encode(
        user_input + tokenizer.eos_token,
        return_tensors="pt"
    )

    # Append to chat history
    if chat_history_ids is not None:
        bot_input_ids = torch.cat(
            [chat_history_ids, new_input_ids],
            dim=-1
        )
    else:
        bot_input_ids = new_input_ids

    # Generate response
    chat_history_ids = model.generate(
        bot_input_ids,
        max_length=1000,
        pad_token_id=tokenizer.eos_token_id,
        do_sample=True,
        top_k=50,
        top_p=0.95,
        temperature=0.75
    )

    # Decode output
    response = tokenizer.decode(
        chat_history_ids[:, bot_input_ids.shape[-1]:][0],
        skip_special_tokens=True
    )

    return response


def main():
    print("=" * 50)
    print(" 🤖 Advanced AI Chatbot (NLP + Deep Learning)")
    print(" Type 'exit' to quit")
    print("=" * 50)

    while True:
        user_input = input("\nYou: ")

        if user_input.lower() in ["exit", "quit", "bye"]:
            print("Bot: Goodbye! 👋")
            break

        response = chatbot_response(user_input)
        print("Bot:", response)


if __name__ == "__main__":
    main()
