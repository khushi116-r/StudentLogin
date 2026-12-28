import sqlite3

# Connect (or create new database)
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# Create table if not exists
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL
)
""")

# Add a test student
cursor.execute("INSERT OR IGNORE INTO students (student_id, password) VALUES (?, ?)", 
               ("S12345","mypassword"))

conn.commit()
conn.close()

print("✅ Database created with test student!")
