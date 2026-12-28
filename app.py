from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("login.html")

@app.route("/login", methods=["POST"])
def login():
    student_id = request.form["studentId"]
    password = request.form["password"]

    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students WHERE student_id=? AND password=?", (student_id, password))
    user = cursor.fetchone()
    conn.close()

    if user:
        return f"<h2>✅ Login Successful</h2><p>Welcome, Student {student_id}</p>"
    else:
        return "<h2>❌ Invalid Student ID or Password</h2><a href='/'>Try Again</a>"

if __name__ == "__main__":
    app.run(debug=True)
