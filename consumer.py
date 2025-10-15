from confluent_kafka import Consumer
import json
import joblib
import numpy as np
from collections import deque

# Load your model
model = joblib.load('model.joblib')

# Kafka consumer configuration
conf = {'bootstrap.servers': 'localhost:9092', 'group.id': 'ml-group', 'auto.offset.reset': 'earliest'}
consumer = Consumer(conf)
consumer.subscribe(['sensor-data'])

# Store recent data for a rolling window
window_size = 10
sensor_windows = {}

while True:
    msg = consumer.poll(1.0)
    if msg is None or msg.error():
        continue

    data = json.loads(msg.value().decode('utf-8'))
    sensor_id = data['sensor_id']
    temp = data['temperature']
    humidity = data['humidity']

    # Update window for this sensor
    if sensor_id not in sensor_windows:
        sensor_windows[sensor_id] = deque(maxlen=window_size)
    sensor_windows[sensor_id].append((temp, humidity))

    # If window is full, perform analytics
    if len(sensor_windows[sensor_id]) == window_size:
        arr = np.array(sensor_windows[sensor_id])
        avg_temp = arr[:,0].mean()
        avg_humidity = arr[:,1].mean()
        features = np.array([[avg_temp, avg_humidity]])
        prediction = model.predict(features)[0]
        print(f"Sensor {sensor_id}, Rolling Avg Temp: {avg_temp:.2f}, Avg Humidity: {avg_humidity:.2f}, Prediction: {prediction:.2f}")

consumer.close()
