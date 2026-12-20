from app import get_connection

conn = get_connection()

try:
    with conn.cursor() as cur:
        cur.execute("""
            CREATE TABLE IF NOT EXISTS public.sensor_data (
                id BIGSERIAL PRIMARY KEY,
                equipment_id VARCHAR(50) NOT NULL,
                temperature DOUBLE PRECISION,
                pressure DOUBLE PRECISION,
                vibration DOUBLE PRECISION,
                status VARCHAR(20),
                recorded_at TIMESTAMPTZ NOT NULL,
                UNIQUE (equipment_id, recorded_at)
            );
        """)

    conn.commit()
    print("Sensor table created successfully")

finally:
    conn.close()