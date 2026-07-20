# SwiftMart Support Assistant

A simple AI-powered customer support assistant built for an online store called SwiftMart. The assistant is designed to answer common customer queries regarding orders, shipping, returns, refunds, and account issues, and will politely decline to answer unrelated questions.

## Features
* AI-driven responses using LangChain and Google's Gemini API
* Custom prompt template instructing the AI to act as a professional customer support agent
* Clean, minimal chat interface using plain HTML, CSS, and JS
* Simple Flask backend with a single API endpoint for processing chat messages

## Technologies Used
* **Python & Flask** (Backend server)
* **LangChain** (LLM orchestration)
* **Gemini API** (Language model via `langchain-google-genai`)
* **HTML/CSS/JS** (Frontend UI)

## Installation Instructions

1. Clone or download this repository.
2. Open a terminal in the project directory.
3. Create a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
   ```
4. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Setup Instructions

1. Copy the example environment file to create a real `.env` file:
   ```bash
   cp .env.example .env
   ```
2. Open `.env` and replace `your_api_key_here` with your actual Google Gemini API key.

## Usage Guide

1. Start the Flask application by running:
   ```bash
   python app.py
   ```
2. Open your web browser and navigate to `http://127.0.0.1:5000`.
3. Type a question into the chat box (e.g., "Where is my order?") and hit Send to test the assistant!

## Project Structure
```text
week-2-ai-support/
├── app.py                # Main Flask application and LangChain logic
├── requirements.txt      # Python dependencies
├── .env.example          # Template for environment variables
├── .gitignore            # Git ignore file
├── README.md             # Project documentation
├── static/
│   ├── chat.js           # Frontend logic to handle sending/receiving messages
│   └── style.css         # Styling for the chat UI
└── templates/
    └── index.html        # Main HTML page for the chat interface
```

## Sample Questions & Responses

**Q:** What is the status of my order #12345?
**A:** Hello! I would be happy to help you check the status of order #12345. Could you please provide the email address associated with your SwiftMart account? Once I have that, I will look up the details for you right away.

**Q:** How do I return a shirt that doesn't fit?
**A:** Hello! I would be happy to help you with your return. To return the shirt, please follow these simple steps:
1. Log into your SwiftMart account.
2. Go to your Order History and select the order containing the shirt.
3. Click on Initiate Return and follow the prompts to print your prepaid shipping label.
Once we receive the item, we will process your refund. Please let me know if you need any further assistance!

**Q:** Do you offer free shipping?
**A:** Hello! Yes, SwiftMart offers free standard shipping on all orders over $50. For orders under $50, we charge a flat shipping rate of $4.99. Please let me know if you have any other questions about your shipping options!

**Q:** I forgot my password, how do I reset my account?
**A:** Hello! I would be happy to help you reset your SwiftMart account password. Please follow these simple steps:
1. Go to the SwiftMart login page.
2. Click on the "Forgot Password" link.
3. Enter the email address associated with your account.
4. Check your inbox for a password reset email and follow the instructions to create a new password.

**Q:** Who is the president of the United States?
**A:** Hello! I am only able to assist with questions related to SwiftMart orders, shipping, returns, refunds, and account help. If you have any questions about our store or your order, please let me know and I will be happy to help!

**Q:** When will my refund be processed?
**A:** Hello! Thank you for contacting SwiftMart. Once we receive your returned item, refunds are typically processed within 5 to 7 business days. The funds will be credited back to your original payment method, though your bank may take a few additional days to post the transaction.
