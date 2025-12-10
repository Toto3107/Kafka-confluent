# Kafka-try

Simple Kafka demo using Docker and Python (`confluent-kafka`) with a producer and consumer for an `orders` topic.

## Prerequisites

- Docker and Docker Compose installed
- Python 3.8+ installed

## Setup

1. **Clone the repository**


2. **Create and activate virtual environment**


3. **Install Python dependencies**
pip install -r requirements.txt

## Start Kafka with Docker

From the project root:
docker-compose up -d

This starts a single-node Kafka broker in KRaft mode on `localhost:9092`.

**Check status:**
docker ps
docker logs -f kafka
**Stop Kafka:**
docker-compose down

## Run the Demo

1. **Start consumer first** (so it receives messages):
python tracker.py 
Output: `Consumer is running and waiting for messages...`

2. **In another terminal**, run producer:
python producer.py 
Output: `Message delivered {...} to orders [0] at offset 0`

3. **Consumer receives** the order details:

Kafka-try/
├── producer.py # Sends JSON orders to 'orders' topic
├── consumer.py # Reads and prints orders from 'orders' topic
├── docker-compose.yaml # Single-node Kafka (KRaft mode)
├── requirements.txt # confluent-kafka
├── README.md
└── .gitignore # Ignores venv/, logs, etc.

## Troubleshooting

- **Kafka won't start**: `docker-compose down -v && docker-compose up`
- **Connection refused**: Verify `docker ps` shows kafka container running
- **Topic not found**: Kafka auto-creates topics on first message

## GitHub Repo Description

> Simple Kafka demo: Docker + Python producer/consumer for orders topic
