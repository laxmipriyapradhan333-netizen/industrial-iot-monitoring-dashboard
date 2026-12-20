import os
import json
import time
import random
from datetime import datetime, timezone
from azure.eventhub import EventHubProducerClient, EventData

producer = EventHubProducerClient.from_connection_string(
    conn_str=os.environ["EVENTHUB_SEND_CONNECTION_STRING"],
    eventhub_name=os.environ["EVENTHUB_NAME"]
)

with producer:
    while True:
        temperature = round(random.uniform(45, 120), 2)

        data = {
            "equipment_id": "MOTOR-001",
            "temperature": temperature,
            "pressure": round(random.uniform(20, 80), 2),
            "vibration": round(random.uniform(0.5, 8), 2),
            "status": "Critical" if temperature > 100 else "Normal",
            "timestamp": datetime.now(timezone.utc).isoformat()
        }

        batch = producer.create_batch()
        batch.add(EventData(json.dumps(data)))
        producer.send_batch(batch)

        print("Data sent successfully:", data)

        time.sleep(5)