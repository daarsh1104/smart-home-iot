import os
import sqlite3
from contextlib import closing
from datetime import datetime, timezone

import paho.mqtt.client as mqtt
from flask import Flask, jsonify
from flask_cors import CORS

from logic import parse_reading

BROKER = os.getenv("MQTT_BROKER", "broker.hivemq.com")
TOPIC = os.getenv("MQTT_TOPIC", "daarsh1104/smarthome/sensor")
DB = os.getenv("DB_PATH", "readings.db")

app = Flask(__name__)
CORS(app)

def run_sql(sql, values=()):
    with closing(sqlite3.connect(DB)) as con, con:
        return con.execute(sql, values).fetchall()

def on_connect(client, userdata, flags, reason_code, properties):
    print("MQTT connected:", reason_code)
    client.subscribe(TOPIC)

def on_message(client, userdata, message):
    r = parse_reading(message.payload)
    if r is None:
        return
    now = datetime.now(timezone.utc).isoformat()
    run_sql("INSERT INTO readings VALUES (?, ?, ?, ?)",
            (now, r["temperature"], r["humidity"], r["alert"]))
    print("Saved:", r)

@app.get("/api/latest")
def latest():
    rows = run_sql("SELECT * FROM readings ORDER BY time DESC LIMIT 1")
    if not rows:
        return jsonify({}), 200
    time, temperature, humidity, alert = rows[0]
    return jsonify(time=time, temperature=temperature,
                   humidity=humidity, alert=bool(alert))

if __name__ == "__main__":
    run_sql("CREATE TABLE IF NOT EXISTS readings "
            "(time TEXT, temperature REAL, humidity REAL, alert INTEGER)")
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    client.on_connect = on_connect
    client.on_message = on_message
    client.connect_async(BROKER, 1883)
    client.loop_start()
    app.run(host="0.0.0.0", port=5000)