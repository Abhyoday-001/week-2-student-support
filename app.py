import os
from flask import Flask, request, jsonify, render_template
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

app = Flask(__name__)

# Basic prompt for our fictional store, "SwiftMart"
system_prompt = """You are a polite, professional customer support agent for a small online store called SwiftMart.
You only answer questions related to orders, shipping, returns, refunds, and account help.
If the customer asks about something else, politely tell them you can only help with store-related issues.
Keep your answers brief and helpful."""

prompt_template = ChatPromptTemplate.from_messages([
    ("system", system_prompt),
    ("user", "{user_question}")
])

# Initialize the Gemini model
# We're just using the API key from the environment
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash", 
    temperature=0.2, 
    api_key=os.getenv("GEMINI_API_KEY")
)

# Create a simple chain
support_chain = prompt_template | llm

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    user_question = data.get("message", "")
    
    if not user_question:
        return jsonify({"error": "Message is empty"}), 400

    try:
        # Call the LangChain pipeline
        response = support_chain.invoke({"user_question": user_question})
        
        # Handle cases where the response content is a list of blocks
        content = response.content
        if isinstance(content, list) and len(content) > 0 and 'text' in content[0]:
            content = content[0]['text']
            
        return jsonify({"response": str(content)})
    except Exception as e:
        print(f"Error calling LLM: {e}")
        return jsonify({"error": "Sorry, I'm having trouble connecting to our system right now."}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
