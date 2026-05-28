from flask import Flask, render_template, request, redirect, url_for
import sqlite3
from werkzeug.utils import secure_filename
import os
import random
import pandas as pd

app = Flask(__name__)

USERNAME = "admin"
PASSWORD = "nmdc2026"

DB_NAME = "maintenance.db"

UPLOAD_FOLDER = "static/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# DATABASE CONNECTION
def get_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


# INITIALIZE DATABASE
def init_db():

    conn = get_db()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS equipment (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            equipment_id TEXT,
            type TEXT,
            health_score INTEGER,
            fuel_level INTEGER,
            engine_temp INTEGER,
            vibration TEXT,
            location TEXT,
            status TEXT,
            risk_level TEXT
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS alerts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            equipment_id TEXT,
            alert_type TEXT,
            message TEXT,
            severity TEXT,
            action TEXT
        )
    """)

    conn.commit()
    conn.close()


# LOGIN
@app.route("/", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        if (
            request.form["username"] == USERNAME
            and request.form["password"] == PASSWORD
        ):
            return redirect(url_for("dashboard"))

    return render_template("login.html")


# DASHBOARD
@app.route("/dashboard")
def dashboard():

    conn = get_db()

    equipment = conn.execute(
        "SELECT * FROM equipment"
    ).fetchall()

    alerts = conn.execute(
        "SELECT * FROM alerts"
    ).fetchall()

    conn.close()

    total = len(equipment)

    healthy = len([
        e for e in equipment
        if e["risk_level"] == "Low"
    ])

    high_risk = len([
        e for e in equipment
        if e["risk_level"] == "High"
    ])

    maintenance_due = len([
        e for e in equipment
        if "Maintenance" in e["status"]
    ])

    return render_template(
        "dashboard.html",
        equipment=equipment,
        alerts=alerts,
        total=total,
        healthy=healthy,
        high_risk=high_risk,
        maintenance_due=maintenance_due
    )


# EQUIPMENT
@app.route("/equipment")
def equipment():

    conn = get_db()

    equipment = conn.execute(
        "SELECT * FROM equipment"
    ).fetchall()

    conn.close()

    return render_template(
        "equipment.html",
        equipment=equipment
    )


# LIVE TRACKING
@app.route("/tracking")
def tracking():

    conn = get_db()

    equipment = conn.execute(
        "SELECT * FROM equipment"
    ).fetchall()

    conn.close()

    return render_template(
        "tracking.html",
        equipment=equipment
    )


# BREAKDOWN
@app.route("/breakdown")
def breakdown():

    conn = get_db()

    equipment = conn.execute(
        "SELECT * FROM equipment"
    ).fetchall()

    conn.close()

    return render_template(
        "breakdown.html",
        equipment=equipment
    )


# FUEL
@app.route("/fuel")
def fuel():

    conn = get_db()

    equipment = conn.execute(
        "SELECT * FROM equipment"
    ).fetchall()

    conn.close()

    return render_template(
        "fuel.html",
        equipment=equipment
    )


# ALERTS
@app.route("/alerts")
def alerts():

    conn = get_db()

    alerts = conn.execute(
        "SELECT * FROM alerts"
    ).fetchall()

    conn.close()

    return render_template(
        "alerts.html",
        alerts=alerts
    )


# ANALYTICS
@app.route("/analytics")
def analytics():

    conn = get_db()

    equipment = conn.execute(
        "SELECT * FROM equipment"
    ).fetchall()

    conn.close()

    return render_template(
        "analytics.html",
        equipment=equipment
    )


# AI PREDICTION
@app.route("/ai-prediction")
def ai_prediction():

    conn = get_db()

    equipment = conn.execute(
        "SELECT * FROM equipment"
    ).fetchall()

    conn.close()

    predictions = []

    for item in equipment:

        probability = 0

        if item["health_score"] < 50:
            probability += 40

        elif item["health_score"] < 70:
            probability += 25

        else:
            probability += 10

        if item["fuel_level"] < 30:
            probability += 15

        if item["engine_temp"] > 80:
            probability += 20

        if item["vibration"] == "High":
            probability += 25

        elif item["vibration"] == "Medium":
            probability += 10

        probability = min(probability, 100)

        if probability >= 70:
            risk = "High"
            action = "Immediate maintenance required"

        elif probability >= 40:
            risk = "Medium"
            action = "Schedule inspection"

        else:
            risk = "Low"
            action = "Continue monitoring"

        predictions.append({

            "equipment": item["equipment_id"],
            "health": item["health_score"],
            "fuel": item["fuel_level"],
            "temperature": item["engine_temp"],
            "vibration": item["vibration"],
            "probability": probability,
            "risk": risk,
            "action": action

        })

    return render_template(
        "ai_prediction.html",
        predictions=predictions
    )


# IMAGE PREDICTION
@app.route("/image-prediction", methods=["GET", "POST"])
def image_prediction():

    result = None

    if request.method == "POST":

        file = request.files.get("image")

        if file and file.filename:

            filename = secure_filename(file.filename)

            path = os.path.join(
                UPLOAD_FOLDER,
                filename
            )

            file.save(path)

            faults = [

                (
                    "Oil Leakage",
                    "Medium",
                    "Inspect hydraulic system"
                ),

                (
                    "Tyre Damage",
                    "High",
                    "Replace tyre immediately"
                ),

                (
                    "Rust/Corrosion",
                    "Low",
                    "Perform corrosion cleaning"
                ),

                (
                    "Crack/Damage",
                    "High",
                    "Structural inspection required"
                ),

                (
                    "Overheating Risk",
                    "Medium",
                    "Check radiator and coolant"
                ),

                (
                    "No Visible Fault",
                    "Low",
                    "Machine healthy"
                )
            ]

            prediction = random.choice(faults)

            result = {

                "image": filename,
                "fault": prediction[0],
                "risk": prediction[1],
                "action": prediction[2]

            }

    return render_template(
        "image_prediction.html",
        result=result
    )


# LIVE SENSORS
@app.route("/live-sensors")
def live_sensors():

    machines = []

    equipment_ids = [

        "DUMPER-101",
        "EXC-203",
        "DRILL-305",
        "LOADER-401",
        "CONV-501"

    ]

    for eq in equipment_ids:

        temperature = random.randint(55, 100)
        fuel = random.randint(20, 100)

        vibration = random.choice([
            "Low",
            "Medium",
            "High"
        ])

        health = random.randint(30, 100)

        risk_score = 0

        if temperature > 85:
            risk_score += 35

        elif temperature > 70:
            risk_score += 20

        if fuel < 30:
            risk_score += 20

        if vibration == "High":
            risk_score += 30

        elif vibration == "Medium":
            risk_score += 15

        if health < 50:
            risk_score += 25

        elif health < 70:
            risk_score += 10

        risk_score = min(risk_score, 100)

        if risk_score >= 70:

            risk = "High"
            alert = "Critical condition"
            action = "Immediate maintenance required"

        elif risk_score >= 40:

            risk = "Medium"
            alert = "Abnormal condition"
            action = "Schedule inspection"

        else:

            risk = "Low"
            alert = "Normal"
            action = "Continue monitoring"

        machines.append({

            "equipment": eq,
            "temperature": temperature,
            "fuel": fuel,
            "vibration": vibration,
            "health": health,
            "risk_score": risk_score,
            "risk": risk,
            "alert": alert,
            "action": action

        })

    return render_template(
        "live_sensors.html",
        machines=machines
    )


# DUMPER MONITOR
@app.route("/dumper-monitor")
def dumper_monitor():

    dumpers = []

    dumper_ids = [
        "DUMPER-101",
        "DUMPER-102",
        "DUMPER-103",
        "DUMPER-104"
    ]

    for dumper in dumper_ids:

        trips = random.randint(12, 20)
        load = random.randint(30, 50)

        productivity = trips * load

        dumpers.append({

            "id": dumper,
            "source": "Zone-A",
            "destination": "Zone-B",
            "load": load,
            "trips": trips,
            "distance": 4.5,
            "fuel": random.randint(8, 20),
            "productivity": productivity,

            "status": random.choice([
                "Loading",
                "In Transit",
                "Dumping",
                "Returning"
            ])

        })

    return render_template(
        "dumper_monitor.html",
        dumpers=dumpers
    )


# MAINTENANCE HISTORY
@app.route("/maintenance-history")
def maintenance_history():

    history = [

        {
            "equipment_id": "EXC-203",
            "maintenance_count": 5,
            "last_date": "25-May-2026",
            "issue": "Hydraulic pressure problem",
            "downtime": "8 hours",
            "action": "Hydraulic pump serviced"
        },

        {
            "equipment_id": "DUMPER-101",
            "maintenance_count": 2,
            "last_date": "18-May-2026",
            "issue": "Tyre wear",
            "downtime": "4 hours",
            "action": "Tyre replaced"
        },

        {
            "equipment_id": "DRILL-305",
            "maintenance_count": 3,
            "last_date": "20-May-2026",
            "issue": "High vibration",
            "downtime": "6 hours",
            "action": "Motor alignment checked"
        }
    ]

    return render_template(
        "maintenance_history.html",
        history=history
    )


# EMERGENCY CENTER
@app.route("/emergency")
def emergency():
    return render_template("emergency.html")


# REPORTS
@app.route("/reports")
def reports():

    conn = get_db()

    equipment = conn.execute(
        "SELECT * FROM equipment"
    ).fetchall()

    alerts = conn.execute(
        "SELECT * FROM alerts"
    ).fetchall()

    conn.close()

    return render_template(
        "reports.html",
        equipment=equipment,
        alerts=alerts
    )


# UPLOAD DATA
@app.route("/upload-data", methods=["GET", "POST"])
def upload_data():

    if request.method == "POST":

        file = request.files.get("file")

        if not file:
            return redirect(url_for("upload_data"))

        if file.filename.endswith(".csv"):
            df = pd.read_csv(file)

        else:
            df = pd.read_excel(file)

        conn = get_db()

        for _, row in df.iterrows():

            conn.execute("""
                INSERT INTO equipment
                (
                    equipment_id,
                    type,
                    health_score,
                    fuel_level,
                    engine_temp,
                    vibration,
                    location,
                    status,
                    risk_level
                )

                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)

            """, (

                row["equipment_id"],
                row["type"],
                int(row["health_score"]),
                int(row["fuel_level"]),
                int(row["engine_temp"]),
                row["vibration"],
                row["location"],
                row["status"],
                row["risk_level"]

            ))

        conn.commit()
        conn.close()

        return redirect(url_for("equipment"))

    return render_template("upload_data.html")


# ADD EQUIPMENT
@app.route("/add-equipment", methods=["GET", "POST"])
def add_equipment():

    if request.method == "POST":

        conn = get_db()

        conn.execute("""
            INSERT INTO equipment
            (
                equipment_id,
                type,
                health_score,
                fuel_level,
                engine_temp,
                vibration,
                location,
                status,
                risk_level
            )

            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)

        """, (

            request.form["equipment_id"],
            request.form["type"],
            request.form["health_score"],
            request.form["fuel_level"],
            request.form["engine_temp"],
            request.form["vibration"],
            request.form["location"],
            request.form["status"],
            request.form["risk_level"]

        ))

        conn.commit()
        conn.close()

        return redirect(url_for("equipment"))

    return render_template("add_equipment.html")


# MAIN
if __name__ == "__main__":

    init_db()

    app.run(debug=True)