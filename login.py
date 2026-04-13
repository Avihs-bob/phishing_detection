from flask import Flask, render_template, request
import sqlite3
from datetime import datetime
import pickle

app = Flask(__name__)

# ===============================
# DATABASE INITIALIZATION
# ===============================
def init_db():
    conn = sqlite3.connect("phishing.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS user_activity (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id TEXT,
            action_type TEXT,
            timestamp TEXT
        )
    """)

    conn.commit()
    conn.close()

init_db()

# ===============================
# LOGGING FUNCTION
# ===============================
def log_activity(user_id, action):
    conn = sqlite3.connect("phishing.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM user_activity
        WHERE user_id = ? AND action_type = ?
    """, (user_id, action))

    if cursor.fetchone() is None:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        cursor.execute("""
            INSERT INTO user_activity (user_id, action_type, timestamp)
            VALUES (?, ?, ?)
        """, (user_id, action, timestamp))

        conn.commit()

    conn.close()

# ===============================
# LOGIN ROUTE
# ===============================
@app.route("/login", methods=["GET", "POST"])
def login():
    uid = request.args.get("uid")

    if not uid:
        return "Invalid access. UID missing.", 400

    if request.method == "POST":
        log_activity(uid, "submitted_credentials")
        return render_template("awareness.html")

    log_activity(uid, "clicked_link")
    return render_template("login.html")

# ===============================
# LOAD ML MODEL
# ===============================
with open("phishing_model.pkl", "rb") as f:
    ml_model = pickle.load(f)

with open("vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

# ===============================
# ADMIN DASHBOARD
# ===============================
@app.route("/admin")
def admin():

    conn = sqlite3.connect("phishing.db")
    cursor = conn.cursor()

    # COUNTS
    cursor.execute("SELECT COUNT(*) FROM user_activity WHERE action_type='email_sent'")
    total_sent = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM user_activity WHERE action_type='clicked_link'")
    total_clicked = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM user_activity WHERE action_type='submitted_credentials'")
    total_submitted = cursor.fetchone()[0]

    # USER DATA
    cursor.execute("SELECT user_id, action_type FROM user_activity")
    rows = cursor.fetchall()

    conn.close()

    user_data = {}

    for user_id, action in rows:
        if user_id not in user_data:
            user_data[user_id] = {
                "clicked": False,
                "submitted": False
            }

        if action == "clicked_link":
            user_data[user_id]["clicked"] = True

        if action == "submitted_credentials":
            user_data[user_id]["submitted"] = True

    user_table = []

    for user_id, actions in user_data.items():
        user_table.append({
            "user_id": user_id,
            "clicked": "Yes" if actions["clicked"] else "No",
            "submitted": "Yes" if actions["submitted"] else "No"
        })

    # RATES
    click_rate = (total_clicked / total_sent * 100) if total_sent else 0
    submission_rate = (total_submitted / total_clicked * 100) if total_clicked else 0

    # PIE DATA
    ignored = total_sent - total_clicked
    reacted = total_clicked

    return render_template(
        "admin.html",
        total_sent=total_sent,
        total_clicked=total_clicked,
        total_submitted=total_submitted,
        click_rate=round(click_rate, 2),
        submission_rate=round(submission_rate, 2),
        user_table=user_table,
        ignored=ignored,
        reacted=reacted
    )

# ===============================
# ML DETECTION
# ===============================
@app.route("/ml-check", methods=["GET", "POST"])
def ml_check():

    prediction = None
    confidence = None

    if request.method == "POST":

        email_text = request.form["email_text"]

        transformed = vectorizer.transform([email_text])
        probs = ml_model.predict_proba(transformed)[0]

        if probs[1] > probs[0]:
            prediction = "Phishing Email"
            confidence = round(probs[1] * 100, 2)
        else:
            prediction = "Legitimate Email"
            confidence = round(probs[0] * 100, 2)

    return render_template(
        "ml_check.html",
        prediction=prediction,
        confidence=confidence
    )

# ===============================
# RUN APP
# ===============================
if __name__ == "__main__":
    app.run(debug=True)