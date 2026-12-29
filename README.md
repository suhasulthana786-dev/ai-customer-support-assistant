🤖 NovaAssist AI – Intelligent Customer Support Assistant

An AI-powered customer support chatbot built using Python, Streamlit, and Google Gemini. NovaAssist AI understands customer questions, maintains conversation context, and provides helpful responses through an interactive chat interface.

🚀 Features

* AI-powered responses: Uses Google Gemini to answer customer queries.
* Conversation memory: Uses previous messages to understand follow-up questions.
* Quick questions: Provides shortcuts for common customer queries.
* Interactive chat interface: Clean and user-friendly Streamlit UI.
* Clear chat: Allows users to reset conversations.
* Customer support knowledge base: Includes delivery, refunds, payments, and support information.

🛠️ Technologies Used

* Python
* Streamlit
* Google Gemini API
* Google GenAI SDK
* Python-dotenv

📁 Project Structure

ai-customer-support-assistant/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── data/
├── src/
└── .streamlit/
    └── secrets.toml  (kept private)

⚙️ Installation and Setup

1. Clone the repository:

git clone https://github.com/suhasulthana786-dev/ai-customer-support-assistant.git

2. Open the project folder:

cd ai-customer-support-assistant

3. Install dependencies:

pip install -r requirements.txt

4. Configure your Gemini API key.

Create .streamlit/secrets.toml and add:

GEMINI_API_KEY = "your_api_key_here"

5. Run the application:

streamlit run app.py

🔐 Security

The Gemini API key is stored in Streamlit secrets and must never be committed to the public repository.

🎯 Project Objective

This project demonstrates the practical application of Generative AI, prompt engineering, conversation history management, and interactive web application development.

👩‍💻 Author

Suha Sulthana

AI & Data Science Engineer

GitHub: suhasulthana786-dev

## 📸 Application Preview

![NovaAssist AI Demo](novaassist-demo.png.jpg)
