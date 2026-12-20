import os
import json
from azure.eventhub import EventHubConsumerClient
from app import get_connection

CONNECTION_STRING = os.environ["EVENTHUB_LISTEN_CONNECTION_STRING"]
EVENTHUB_NAME = os.environ["EVENTHUB_NAME"]

def on_event(partition_context, event):
    if event is None:
        return

    data = json.loads(event.body_as_str())

    print("Data received:", data)

    conn = get_connection()

    try:
        with conn.cursor() as cur:
            cur.execute("""
                INSERT INTO public.sensor_data (
                    equipment_id,
                    temperature,
                    pressure,
                    vibration,
                    status,
                    recorded_at
                )
                VALUES (%s, %s, %s, %s, %s, %s)
                ON CONFLICT (equipment_id, recorded_at)
                DO NOTHING
            """, (
                data["equipment_id"],
                data["temperature"],
                data["pressure"],
                data["vibration"],
                data["status"],
                data["timestamp"]
            ))

        conn.commit()
        print("Data saved to PostgreSQL successfully")

    finally:
        conn.close()

client = EventHubConsumerClient.from_connection_string(
    conn_str=CONNECTION_STRING,
    consumer_group="$Default",
    eventhub_name=EVENTHUB_NAME
)

print("Industrial Consumer started...")

with client:
    client.receive(
        on_event=on_event,
        starting_position="@latest"
    )