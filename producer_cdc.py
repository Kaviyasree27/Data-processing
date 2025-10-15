from confluent_kafka import Producer
import json
import random
import time

conf = {'bootstrap.servers': 'localhost:9092'}
producer = Producer(conf)

def delivery_report(err, msg):
    if err:
        print(f'Message delivery failed: {err}')
    else:
        print(f'Message delivered to {msg.topic()} [{msg.partition()}]')

topic = 'cdc-topic'

def produce_messages():
    while True:
        data = {
            'feature1': random.uniform(0, 2),
            'feature2': random.uniform(0, 2),
            'target': random.choice([0, 1])
        }
        producer.produce(topic, json.dumps(data), callback=delivery_report)
        producer.poll(0)
        time.sleep(1)

if __name__ == '__main__':
    produce_messages()
