from confluent_kafka import Producer
import uuid
import json

producer_config = {
    "bootstrap.servers": "localhost:9092"
}
producer = Producer(producer_config)


def delivery_report(err, msg):
    if err is not None:
        print(f"Message delivery failed: {err}")
    else:
        print(
            f"Message delivered {msg.value().decode('utf-8')} "
            f"to {msg.topic()} [{msg.partition()}] at offset {msg.offset()}"
        )


order = {
    "order_id": str(uuid.uuid4()),
    "user": "leo",
    "product": "Nano Drone",
    "quantity": 2,
}

value = json.dumps(order).encode("utf-8")
producer.produce("orders", value=value, callback=delivery_report)
producer.flush()
