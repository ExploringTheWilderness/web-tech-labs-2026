import json
import functools
import logging
from datetime import datetime

import pika

RABBITMQ_HOST = "localhost"
RABBITMQ_PORT = 5672
EXCHANGE_NAME = "cars_events_exchange"
QUEUE_NAME = "cars_events_queue"
ROUTING_KEY = "cars.events"

logger = logging.getLogger("rabbitmq")


def _publish(event_type: str, data: dict) -> None:
    try:
        connection = pika.BlockingConnection(
            pika.ConnectionParameters(host=RABBITMQ_HOST, port=RABBITMQ_PORT)
        )
        channel = connection.channel()

        channel.exchange_declare(exchange=EXCHANGE_NAME, exchange_type="direct", durable=True)
        channel.queue_declare(queue=QUEUE_NAME, durable=True)
        channel.queue_bind(queue=QUEUE_NAME, exchange=EXCHANGE_NAME, routing_key=ROUTING_KEY)

        message = json.dumps(
            {"event": event_type, "data": data, "timestamp": datetime.utcnow().isoformat()},
            ensure_ascii=False,
        )

        channel.basic_publish(
            exchange=EXCHANGE_NAME,
            routing_key=ROUTING_KEY,
            body=message.encode("utf-8"),
            properties=pika.BasicProperties(
                delivery_mode=2,
                content_type="application/json",
            ),
        )

        connection.close()
        logger.info("Published %s event to RabbitMQ", event_type)
    except Exception as e:
        logger.warning("RabbitMQ unavailable, skipping event: %s", e)


def car_event(event_type: str):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            result = func(*args, **kwargs)
            try:
                data = {
                    "id": result.id,
                    "firm": result.firm,
                    "model": result.model,
                    "year": result.year,
                    "power": result.power,
                    "color": result.color,
                    "price": result.price,
                    "dealer_id": result.dealer_id,
                }
                _publish(event_type, data)
            except Exception as e:
                logger.warning("Failed to build event payload: %s", e)
            return result
        return wrapper
    return decorator
