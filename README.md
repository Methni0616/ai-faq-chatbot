

---

# 🤖 AI FAQ Chatbot (Offline Version)

Welcome to  **AI FAQ Chatbot**, an **offline chatbot** that answers frequently asked questions about:

* University programs
* Internships
* POS systems
* Pet adoption
* General tech topics

Designed for **learning, demos, and personal projects**, this chatbot can easily be upgraded to a real AI chatbot with **OpenAI API integration** in the future.

![Chatbot Screenshot](images/screenshot.png)

---

## ✨ Features

* ✅ Offline **rule-based FAQ system** with 50+ predefined answers
* ✅ Friendly greetings (`hi`, `hello`, `how are you?`)
* ✅ **Fallback messages** for unknown questions
* ✅ Modern **web UI** with chat bubbles
* ✅ Scrollable chat window and input box for smooth interaction
* ✅ Fully **Python + Flask based** (no API key required)

---

## 📚 FAQ Categories

| Category         | Examples                                                               |
| ---------------- | ---------------------------------------------------------------------- |
| **University**   | Courses, Faculty, Admissions, Library, Labs, Scholarships, Campus life |
| **Internship**   | Process, Duration, Stipend, Companies, Guidance                        |
| **POS System**   | Inventory, Sales, Reports, Payment Methods                             |
| **Pet Adoption** | Process, Types, Fees, Volunteering, Pet Care Tips                      |
| **General Tech** | AI, Machine Learning, Python, JavaScript, Databases, Cybersecurity     |

---

## 🏗 Project Structure

```
ai-faq-chatbot/
│
├─ chatbot.py          # Python chatbot logic (offline)
├─ app.py              # Flask server
├─ templates/
│   └─ index.html      # Frontend chat UI
├─ static/
│   └─ style.css       # Modern chat UI styling
└─ images/
    └─ screenshot.png  # Example screenshot
```

---

## ⚡ Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/Methni0616/ai-faq-chatbot
cd ai-faq-chatbot
```

### 2️⃣ Create a virtual environment (optional but recommended)

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

### 3️⃣ Install dependencies

```bash
pip install flask
```

---

## 🚀 Running the Chatbot

```bash
python app.py
```

Open your browser and go to:

```
http://127.0.0.1:5000/
```

Type a message and start chatting!

> To exit, close the browser or press `Ctrl+C` in terminal.

---

## 💬 Usage Examples

```
You: hi
Bot: Hello! How can I help you today?

You: internship
Bot: Internships help students gain real-world industry experience.

You: how are you
Bot: I'm just a chatbot, but I'm doing great! How about you?

You: tell me about AI
Bot: AI stands for Artificial Intelligence, which allows machines to perform tasks like humans.

You: unknown question
Bot: Sorry, I’m not an expert on that topic. Maybe try asking about University, Internship, POS System, Pet Adoption, General Tech?
```

---

## 🌟 Future Upgrades

* Integrate **OpenAI API** for real AI responses
* Add **typing animation** for bot messages
* Enhance **UI animations and mobile responsiveness**
* Deploy as a **web app** or **mobile-friendly version**

---

## 🛠 Contributing

Contributions are welcome! Feel free to **fork this repo**, submit a pull request, or suggest new features and FAQs.

---

## 📄 License

This project is licensed under the **MIT License**.

---


