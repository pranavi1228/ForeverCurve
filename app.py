from flask import Flask, render_template, request,redirect,session
import sqlite3

app = Flask(__name__)
app.secret_key = "supersecretkey"
# ----------------------------
# Database Initialization
# ----------------------------
def init_db():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS consultations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            category TEXT
        )
    """)
    conn.commit()
    conn.close()

# Initialize database
init_db()

# ----------------------------
# Routes
# ----------------------------

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/men")
def men():
    return render_template("men.html")

@app.route("/women")
def women():
    return render_template("women.html")

@app.route("/kids")
def kids():
    return render_template("kids.html")

@app.route("/consultation", methods=["GET", "POST"])
def consultation():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        category = request.form["category"]

        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO consultations (name, email, category) VALUES (?, ?, ?)",
            (name, email, category)
        )
        conn.commit()
        conn.close()

        return redirect("/consultation?success=1")

    return render_template("consultation.html")

@app.route("/admin")
def admin():
    if not session.get("admin"):
        return redirect("/login")

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM consultations")
    data = cursor.fetchall()
    conn.close()

    return render_template("admin.html", consultations=data)

# ----------------------------
# Run App
# ----------------------------
@app.route("/delete/<int:id>")
def delete(id):
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM consultations WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect("/admin")
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        # Simple hardcoded admin check
        if username == "admin" and password == "1234":
            session["admin"] = True
            return redirect("/admin")
        else:
            return "Invalid credentials"

    return render_template("login.html")
@app.route("/logout")
def logout():
    session.pop("admin", None)
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
