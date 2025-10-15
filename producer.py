from confluent_kafka import Producer
import json
import random
import time

conf = {'bootstrap.servers': 'localhost:9092'}
producer = Producer(conf)

def delivery_report(err, msg):
    if err is not None:
        print(f'Message delivery failed: {err}')
    else:
        print(f'Message delivered to {msg.topic()} [{msg.partition()}]')

topic = 'sensor-data'

def produce_messages():
    while True:
        data = {
            'sensor_id': random.randint(1, 10),
            'temperature': random.uniform(20.0, 30.0),
            'humidity': random.uniform(30.0, 60.0),
            'timestamp': int(time.time())
        }
        producer.produce(topic, json.dumps(data), callback=delivery_report)
        producer.poll(0)
        time.sleep(1)

if __name__ == '__main__':
    produce_messages()
