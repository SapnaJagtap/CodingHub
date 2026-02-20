from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

# ---------------- DATABASE QUERY ---------------- #

def query_books(keyword):
    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT title, author, available, summary
    FROM books 
    WHERE title LIKE ? OR author LIKE ? OR category LIKE ?
    """, (f"%{keyword}%", f"%{keyword}%", f"%{keyword}%"))

    results = cursor.fetchall()
    conn.close()
    return results

# ---------------- CHATBOT LOGIC ---------------- #

def chatbot_response(message):
    message_lower = message.lower()

    # ✅ SMART GREETINGS
    if "good morning" in message_lower:
        return "Good Morning ☀️ Ready for some reading today?"

    elif "good evening" in message_lower:
        return "Good Evening 🌙 Looking for a relaxing book?"

    elif "good afternoon" in message_lower:
        return "Good Afternoon 😄 Need help finding something interesting?"

    elif any(word in message_lower for word in ["hello", "hi", "hey"]):
        return "Hello 😄 How can I help you today?<br>📚 You can ask about books or summaries!"

    # ✅ SUMMARY INTENT
    elif "summary" in message_lower:
        keyword = message_lower.replace("summary", "").strip()
        books = query_books(keyword)

        if books:
            book = books[0]
            return f"📖 <b>{book[0]}</b><br>{book[3]}"
        else:
            return "Book not found 😢"

    # ✅ AVAILABILITY INTENT
    elif "available" in message_lower:
        keyword = message_lower.replace("available", "").strip()
        books = query_books(keyword)

        if books:
            return "Yes ✅ Available" if books[0][2] else "Not Available ❌"
        else:
            return "Book not found 😢"

    # ✅ DEFAULT → SEARCH
    else:
        books = query_books(message)

        if books:
            response = "Here’s what I found:<br>"
            for book in books:
                status = "Available ✅" if book[2] else "Not Available ❌"
                response += f"{book[0]} by {book[1]} — {status}<br>"
            return response
        else:
            return "No matching books found 📚😢"

# ---------------- ROUTES ---------------- #

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json["message"]
    response = chatbot_response(user_message)
    return jsonify({"response": response})

# ---------------- RUN APP ---------------- #

if __name__ == "__main__":
    app.run(debug=True)