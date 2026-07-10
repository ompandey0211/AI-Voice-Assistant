# 🤖 AI Voice Assistant

An AI-powered Voice Assistant built with **Python** and **Streamlit** that supports intelligent conversations, voice interaction, AI image generation, and image editing through a clean web interface.

---

## 🚀 Features

* 💬 AI-powered chatbot
* 🎤 Voice input (Speech-to-Text)
* 🔊 Voice responses (Text-to-Speech)
* 🖼️ AI image generation from text prompts
* 🎨 AI image editing
* ⚡ Interactive Streamlit interface
* 🔐 Secure API key management using `.env`

---

## 🛠️ Technologies Used

* Python
* Streamlit
* OpenAI / LLM API
* Hugging Face API
* SpeechRecognition
* gTTS / pyttsx3
* Pillow (PIL)
* python-dotenv

---

## 📁 Project Structure

```text
AI-Voice-Assistant/
│── app.py
│── chatbot.py
│── image_generator.py
│── voice_input.py
│── voice_output.py
│── config.py
│── requirements.txt
│── README.md
│── .env
│── .gitignore
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/ompandey0211/AI-Voice-Assistant.git
cd AI-Voice-Assistant
```

### 2. Create a virtual environment

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create a `.env` file

Add your API keys:

```env
OPENAI_API_KEY=your_openai_api_key
HUGGINGFACE_API_KEY=your_huggingface_api_key
```

### 5. Run the application

```bash
streamlit run app.py
```

---

## 📸 Screenshots

Add screenshots of your application here.

Example:

* Home Screen
* Voice Chat
* Image Generation
* Image Editing

---

## 📌 Future Improvements

* AI memory for personalized conversations
* Multiple AI models
* PDF and document chat
* Camera and image understanding
* Multi-language support
* Dark mode
* Conversation history
* File upload support

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome. Feel free to fork this repository and submit a pull request.

---

## 📄 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

**Om Pandey**

GitHub: https://github.com/ompandey0211
