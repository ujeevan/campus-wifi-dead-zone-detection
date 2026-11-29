
from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
import os

app = Flask(__name__)
app.secret_key = "campus-wifi-project"

# Database path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

INSTANCE_DIR = os.path.join(BASE_DIR, "instance")
os.makedirs(INSTANCE_DIR, exist_ok=True)

DATABASE = os.path.join(INSTANCE_DIR, "database.db")


# Create database connection
def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# Automatically create database and table
def initialize_database():
    conn = get_db()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS wifi_reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            building TEXT NOT NULL,
            location TEXT NOT NULL,
            signal_strength REAL NOT NULL,
            status TEXT NOT NULL,
            notes TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()

    print("Database created successfully!")


def get_signal_status(signal):
    if signal >= -50:
        return "Excellent"
    elif signal >= -67:
        return "Good"
    elif signal >= -75:
        return "Weak"
    return "Dead Zone"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/report", methods=["GET", "POST"])
def report():

    if request.method == "POST":
        building = request.form.get("building", "").strip()
        location = request.form.get("location", "").strip()
        signal = request.form.get("signal_strength", "").strip()
        notes = request.form.get("notes", "").strip()

        if not building or not location or not signal:
            flash("Please fill all required fields.")
            return redirect(url_for("report"))

        try:
            signal = float(signal)
        except ValueError:
            flash("Invalid signal strength.")
            return redirect(url_for("report"))

        if not -120 <= signal <= 0:
            flash("Signal must be between -120 and 0 dBm.")
            return redirect(url_for("report"))

        status = get_signal_status(signal)

        conn = get_db()

        conn.execute("""
            INSERT INTO wifi_reports
            (building, location, signal_strength, status, notes)
            VALUES (?, ?, ?, ?, ?)
        """, (building, location, signal, status, notes))

        conn.commit()
        conn.close()

        flash("Report submitted successfully!")

        return redirect(url_for("dashboard"))

    return render_template("report.html")


@app.route("/dashboard")
def dashboard():

    conn = get_db()

    reports = conn.execute(
        "SELECT * FROM wifi_reports ORDER BY id DESC"
    ).fetchall()

    total = len(reports)

    dead_zones = sum(
        1 for r in reports if r["status"] == "Dead Zone"
    )

    weak = sum(
        1 for r in reports if r["status"] == "Weak"
    )

    good = sum(
        1 for r in reports
        if r["status"] in ["Good", "Excellent"]
    )

    conn.close()

    return render_template(
        "dashboard.html",
        reports=reports,
        total=total,
        dead_zones=dead_zones,
        weak=weak,
        good=good
    )


@app.route("/health")
def health():
    return {"status": "healthy"}, 200


# Initialize database for both Flask and Gunicorn
initialize_database()

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )