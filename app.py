from flask import Flask, render_template, request, jsonify
from groq import Groq
import sqlite3
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# Configure Gemini
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Database schema to send to Gemini so it understands your tables
DB_SCHEMA = """
You are an expert SQL assistant. Convert natural language questions to SQLite SQL queries.

Database schema:
TABLE employees (
    id INTEGER PRIMARY KEY,
    name TEXT,
    department TEXT,
    role TEXT,
    salary INTEGER,
    city TEXT,
    join_date TEXT
)

TABLE projects (
    id INTEGER PRIMARY KEY,
    project_name TEXT,
    department TEXT,
    status TEXT,
    budget INTEGER,
    start_date TEXT,
    end_date TEXT
)

TABLE sales (
    id INTEGER PRIMARY KEY,
    product TEXT,
    category TEXT,
    quantity INTEGER,
    revenue INTEGER,
    sale_date TEXT,
    region TEXT
)

Rules:
- Return ONLY the SQL query, nothing else
- No explanations, no markdown, no backticks
- Use SQLite syntax
- Always use proper column names from the schema above
"""

def get_sql_from_gemini(question):
    prompt = DB_SCHEMA + f"\nQuestion: {question}\nSQL Query:"
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}]
    )
    sql = response.choices[0].message.content.strip()
    sql = sql.replace("```sql", "").replace("```", "").strip()
    return sql

def run_query(sql):
    conn = sqlite3.connect("company.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute(sql)
    rows = cursor.fetchall()
    columns = [desc[0] for desc in cursor.description]
    results = [dict(row) for row in rows]
    conn.close()
    return columns, results

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/query", methods=["POST"])
def query():
    try:
        data = request.get_json()
        question = data.get("question", "")

        if not question:
            return jsonify({"error": "Please enter a question"}), 400

        # Step 1: Get SQL from Gemini
        sql = get_sql_from_gemini(question)

        # Step 2: Run SQL on database
        columns, results = run_query(sql)

        return jsonify({
            "question": question,
            "sql": sql,
            "columns": columns,
            "results": results,
            "count": len(results)
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)