# PINKAI — Business AI Assistant

PINKAI is a professional internal AI assistant built with Python and Streamlit. It is designed to help teams with drafting updates, summarizing work, answering common questions, planning actions, and supporting day-to-day business communication.

---

## Core business use case

This version is positioned as an internal productivity assistant for a company rather than a consumer demo app. It is ideal for:

- team updates and internal communications
- support and customer response drafting
- project summaries and next-step planning
- operational knowledge assistance
- lightweight content generation for business workflows

---

## Features

- conversational AI assistant for business tasks
- quick action buttons for common work prompts
- professional dark business interface
- optional voice input and output
- optional AI image generation for marketing or concept tasks
- secure environment-based API configuration

---

## Tech stack

- Python
- Streamlit
- Groq API for chat responses
- OpenAI API for optional image generation
- SpeechRecognition for voice input
- pyttsx3 for voice output
- python-dotenv for configuration

---

## Project structure

```text
AI_Chatbot/
│── app.py
│── chatbot.py
│── config.py
│── image_generator.py
│── voice_input.py
│── voice_output.py
│── requirements.txt
│── README.md
│── .env
│── .env.example
```

---

## Setup

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd AI_Chatbot
```

### 2. Create a virtual environment

Windows:

```powershell
python -m venv venv
venv\Scripts\activate
```

macOS/Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create a `.env` file

```bash
copy .env.example .env
```

Then add your keys:

```env
COMPANY_NAME=Your Company
BUSINESS_USE_CASE=internal knowledge and operations assistant
GROQ_API_KEY=your_groq_key
OPENAI_API_KEY=your_openai_key
ENABLE_IMAGE_GENERATION=true
GROQ_MODEL=llama-3.3-70b-versatile
```

### 5. Run the app

```bash
streamlit run app.py
```

---

## Company-ready usage flow

1. Open the app and review the quick action buttons.
2. Choose a task such as drafting an internal update or planning next steps.
3. Ask a business question directly in chat.
4. Enable voice input if needed for employee-facing demos or meetings.
5. Use the image feature only when the OpenAI image service is configured.

---

## Production considerations

For a real corporate rollout, the next upgrades should include:

- user authentication
- persistent chat storage
- admin panel and usage analytics
- document upload and retrieval
- role-based access controls
- secure deployment with environment management

---

## License

This project is provided as-is for business evaluation and customization.
