# AI Data Query Assistant

A Flask web application that converts natural language questions into SQL queries using AI (Groq LLM) and fetches results from a database instantly.

## Features
- Natural language to SQL conversion using Groq AI (LLaMA 3.3)
- Sample question buttons for quick testing
- Generated SQL query displayed with results
- 3 sample tables: employees, projects, sales
- Clean responsive UI

## Tech Stack
Python, Flask, Groq API, SQLite, HTML, CSS, JavaScript

## How to Run
1. Clone this repo
2. Install dependencies: `pip install -r requirements.txt`
3. Get a free Groq API key at console.groq.com
4. Create `.env` file: `GROQ_API_KEY=your_key_here`
5. Setup database: `python setup_database.py`
6. Run: `python app.py`
7. Open: `http://127.0.0.1:5000`

## Sample Questions
- Show all employees in Data Engineering
- Who earns more than 70000?
- Show top 3 highest paid employees
- What is the total revenue by product?
- Which projects are in progress?