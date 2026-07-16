# Healthcare Chatbot

An AI-powered Healthcare Chatbot built using FastAPI and React. The chatbot provides general healthcare information by answering user queries related to common symptoms, diseases, medications, healthy lifestyle, and preventive care. It is designed to offer quick, informative, and user-friendly responses for educational purposes.

## Features

- AI-powered healthcare assistant
- Interactive chat interface
- FastAPI backend
- React frontend
- Responsive and user-friendly UI
- REST API integration
- Easy to extend with new healthcare features

## Tech Stack

- Python
- FastAPI
- React.js
- JavaScript
- HTML
- CSS
- Google Gemini API

## Project Structure

```
healthcare-chatbot/
│
├── backend/
│   ├── main.py
│   ├── chatbot.py
│   ├── prompts.py
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── index.html
│
└── README.md
```

## Installation

### Backend

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

## Usage

1. Start the FastAPI backend.
2. Start the React frontend.
3. Open the application in your browser.
4. Ask healthcare-related questions and receive AI-generated responses.

## Disclaimer

This chatbot is intended for educational and informational purposes only. It does not replace professional medical advice, diagnosis, or treatment. Always consult a qualified healthcare professional for medical concerns.

## Author

**Ayush Kumar**

B.Tech CSE (AI & ML) Student  
Nextwave Institute of Advanced Technology

