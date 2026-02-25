
# 📘 `README.md`

This README explains **architecture**, not just “how to run” — very good for reviewers or future you.

```markdown
# 🧠 Homework Assistant (Agentic AI)

An agent-based homework assistant built using the **OpenAI Agents SDK**.  
The system accepts an image (and optional text), determines whether it is a valid homework problem, identifies the subject, and routes it to a specialized tutor agent for a step-by-step solution.

---

## 🚀 Features

- 📷 Image-based homework input (OCR + vision reasoning)
- 🛡️ Guardrail to block non-homework content
- 🧭 Triage agent to route by subject (Math, History, etc.)
- 🧑‍🏫 Specialized tutor agents
- 📦 Structured JSON output
- 🌐 FastAPI backend (Postman-ready)

---

## 🏗️ Architecture Overview

```

Request (image + text)
↓
Vision Agent
(extracts text, subject, difficulty)
↓
Guardrail Agent
(is this homework?)
↓
Triage Agent
(route by subject)
↓
Specialized Tutor Agent
(step-by-step solution)

```

---

## 📁 Project Structure

```

homework_assistant/
│
├── app/
│   ├── main.py          # Orchestrates agent execution
│   ├── context.py       # Shared HomeworkContext
│   └── config.py        # Model & config constants
│
├── agents_local/
│   ├── vision_agent.py
│   ├── triage_agent.py
│   └── tutors/
│       ├── math_agent.py
│       └── history_agent.py
│
├── guardrails/
│   ├── guardrail_agent.py
│   └── homework_guardrail.py
│
├── utils/
│   └── image_loader.py
│
├── server.py            # FastAPI entrypoint
├── requirements.txt
├── .gitignore
└── README.md

````

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository

```bash
git clone https://github.com/your-username/homework-assistant.git
cd homework-assistant
````

### 2️⃣ Create virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Configure environment variables

Create a `.env` file:

```env
OPENAI_API_KEY=your_api_key_here
```

---

## ▶️ Running the Server

```bash
python -m homework_assistant.server
```

Server runs at:

```
http://localhost:8000
```

---

## 🧪 Testing with Postman

**POST** `/solve`

* Body type: `form-data`
* Fields:

  * `image` → file upload
  * `extra_text` → optional text

Response:

* JSON solution OR guardrail rejection

---

## 🧠 Tech Stack

* Python 3.10+
* FastAPI
* OpenAI Agents SDK
* GPT-4o (Vision + Reasoning)
* Pydantic

---

## 🛡️ Notes

* Uploaded images are stored temporarily and ignored by Git
* Guardrails prevent misuse
* Context object is shared across all agents

---

## 📌 Future Improvements

* Add Physics & Chemistry tutors
* Persist solutions to a database
* Frontend UI
* Streaming responses

---

## 📄 License

MIT

````

---

## ✅ Final checklist before pushing

Run these **once**:

```bash
git status
git add .
git commit -m "Initial agentic homework assistant"
git push origin main
````

---

If you want next:

* 📄 **API documentation**
* 🧪 **Unit tests**
* 🐳 **Dockerfile**
* 🌍 **Deployment (Railway / Render / Fly.io)**

Just say the word 👌
