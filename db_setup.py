import sqlite3

conn = sqlite3.connect("library.db")
cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS books")  # 🔥 IMPORTANT FIX

cursor.execute("""
CREATE TABLE books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    author TEXT,
    category TEXT,
    available INTEGER,
    summary TEXT
)
""")

books = [
    ("Atomic Habits", "James Clear", "Self-help", 1,
     "A practical guide on building good habits and breaking bad ones using small daily improvements."),

    ("Deep Learning", "Ian Goodfellow", "Machine Learning", 1,
     "A comprehensive introduction to deep learning covering neural networks, optimization, and AI techniques."),

    ("Clean Code", "Robert C. Martin", "Programming", 0,
     "A handbook of best practices for writing clean, maintainable, and efficient code."),

    ("Python Crash Course", "Eric Matthes", "Programming", 1,
     "A fast-paced introduction to Python programming focusing on practical projects and exercises."),

    ("The Alchemist", "Paulo Coelho", "Fiction", 1,
     "A philosophical novel about following your dreams and listening to your heart.")
]

cursor.executemany(
    "INSERT INTO books (title, author, category, available, summary) VALUES (?, ?, ?, ?, ?)",
    books
)

conn.commit()
conn.close()

print("Database Reset & Updated ✅")