from flask import Flask, jsonify
import psycopg2
import os

app = Flask(__name__)


def get_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        sslmode="require",
        connect_timeout=10
    )


@app.route("/")
def home():
    return jsonify({
        "message": "Backend Running Successfully"
    })


@app.route("/db")
def database():
    conn = get_connection()
    conn.close()
    return jsonify({
        "message": "Database Connected Successfully"
    })


@app.route("/api/employees")
def employees():
    conn = get_connection()

    try:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT id, name, department
                FROM public.employees
                ORDER BY id
            """)
            rows = cur.fetchall()

        return jsonify([
            {
                "id": row[0],
                "name": row[1],
                "department": row[2]
            }
            for row in rows
        ])

    finally:
        conn.close()


@app.route("/api/sensors")
def sensors():
    conn = get_connection()

    try:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT id, equipment_id,
                       temperature, pressure,
                       vibration, status, recorded_at
                FROM public.sensor_data
                ORDER BY recorded_at DESC
                LIMIT 100
            """)
            rows = cur.fetchall()

        return jsonify([
            {
                "id": row[0],
                "equipment_id": row[1],
                "temperature": row[2],
                "pressure": row[3],
                "vibration": row[4],
                "status": row[5],
                "timestamp": row[6].isoformat()
            }
            for row in rows
        ])

    finally:
        conn.close()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)