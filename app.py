from flask import Flask, request, jsonify, send_from_directory
from pydantic import BaseModel
import sqlite3

app = Flask(__name__)

class TicketResult(BaseModel):
    category: str
    priority: str
    sentiment: str
    team: str
    reply: str

def classify_ticket(ticket):
    text = ticket.lower()

    if any(word in text for word in ["charged", "payment", "refund", "bill"]):
        category = "Billing"
        team = "Payments Team"
    elif any(word in text for word in ["crash", "error", "bug", "not working"]):
        category = "Bug Report"   
        team = "Technical Team"
    elif any(word in text for word in ["login", "password", "account"]):
        category = "Account"
        team = "Account Team"
    else:
        category = "Other"
        team = "General Support"

    if any(word in text for word in ["urgent", "immediately", "today"]):
        priority = "P2"
        sentiment = "Frustrated"
    else:
        priority = "P3"
        sentiment = "Neutral"

    reply = "Sorry for the inconvenience. Our team will check your issue and update you shortly."

    return TicketResult(
        category=category,
        priority=priority,
        sentiment=sentiment,
        team=team,
        reply=reply
    )

def save_ticket(ticket, result):
    con = sqlite3.connect("tickets.db")
    con.execute("""
        CREATE TABLE IF NOT EXISTS tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ticket TEXT,
            category TEXT,
            priority TEXT,
            sentiment TEXT,
            team TEXT,
            reply TEXT
        )
    """)
    con.execute(
        """
        INSERT INTO tickets (ticket, category, priority, sentiment, team, reply)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            ticket,
            result.category,
            result.priority,
            result.sentiment,
            result.team,
            result.reply,
        ),
    )
    con.commit()
    con.close()

@app.route("/")   
def home():
    return send_from_directory(".", "index.html")

@app.route("/triage", methods=["POST"])
def triage():
    data = request.get_json(silent=True) or {}
    ticket = data.get("ticket") or request.form.get("ticket") or ""
    if not ticket.strip():
        return jsonify({"error": "Please enter a ticket"}), 400

    result = classify_ticket(ticket)
    save_ticket(ticket, result)   

    return jsonify(result.model_dump())
@app.route("/style.css")
def style():
    return send_from_directory(".", "style.css")

@app.route("/script.js")
def script():
    return send_from_directory(".", "script.js")
if __name__ == "__main__":
    app.run(debug=True)
    

 con.execute("""    return jsonify(result.model_dump(
        INSERT INTO tickets
        (ticket, category, priority, sentiment, team, reply)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (ticket, result.category, result.priority,
          result.sentiment, result.team, result.reply))