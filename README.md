# 🗄️ SQL Query Generator

An AI-powered SQL Query Generator built using Streamlit and a locally deployed Large Language Model (Llama 3 via Ollama).

This application converts natural language instructions into properly structured SQL queries instantly.

---

## 🚀 Project Overview

The SQL Query Generator allows users to input plain English instructions such as:

"Create a table with 10 people and insert sample data"

The system generates valid SQL statements including CREATE, INSERT, SELECT, UPDATE, and DELETE queries.

This tool focuses purely on SQL generation and does not execute or modify any database.

---

## ✨ Features

- Convert natural language to SQL
- Supports CREATE, INSERT, SELECT, UPDATE, DELETE
- Professional dual-column user interface
- Query history tracking
- Download generated SQL as .sql file
- Fully offline functionality
- Clean and structured layout

---

## 🛠️ Tech Stack

- Python
- Streamlit
- Ollama
- Llama 3
- Requests

---

## 📂 Project Structure

project/
│
├── app.py
├── llm.py
├── requirements.txt
└── README.md

---

## ⚙️ Setup Instructions

1. Install required dependencies:

pip install -r requirements.txt

2. Install Ollama from:
https://ollama.com

3. Pull the required model:

ollama pull llama3

Ensure Ollama is running before launching the application.

---

## ▶️ Run the Application

streamlit run app.py

Open in browser:
http://localhost:8501

---

## 🧪 Example Inputs

- Create a table with 5 employees
- Create a student table with id, name, marks and insert 3 rows
- Generate a products table with price and category
- Create a table for top 10 billionaires
- Show top 10 sales

---

## 🧠 How It Works

1. The user enters a natural language request.
2. The application sends a structured prompt to a locally running LLM.
3. The LLM generates syntactically correct SQL code.
4. The SQL is displayed in the output section.
5. The query is stored in history for reference.

Note:
This application generates SQL code only.
It does not connect to or modify any database.

---

## 🎯 Use Cases

- SQL learning and practice
- AI-assisted query generation
- Educational demonstrations
- Developer productivity tool
- Prompt engineering experiments

---

## 📌 Learning Outcomes

- Prompt Engineering
- Local LLM Deployment
- REST API Communication
- Streamlit UI Development
- Session State Management
- Modular Python Project Structure

---

## 📄 License

This project is intended for educational and demonstration purposes.
