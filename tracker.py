from confluent_kafka import Consumer
import json

consumer_config = {
    "bootstrap.servers": "localhost:9092",
    "group.id": "order_group",
    "auto.offset.reset": "earliest",
}

consumer = Consumer(consumer_config)
consumer.subscribe(["orders"])

print("Consumer is running and waiting for messages...")

try:
    while True:
        msg = consumer.poll(1.0)
        if msg is None:
            continue
        if msg.error():
            print(f"Consumer error: {msg.error()}")
            continue

        value = msg.value().decode("utf-8")
        order = json.loads(value)
        print(
            f"Received order: {order['order_id']} for "
            f"{order['quantity']} x {order['product']} by {order['user']}"
        )
except KeyboardInterrupt:
    print("Consumer interrupted")
finally:
    consumer.close()
