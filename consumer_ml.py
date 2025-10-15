from confluent_kafka import Consumer
from sklearn.linear_model import SGDClassifier
from sklearn.preprocessing import StandardScaler
import numpy as np
import json

# Initialize incremental model and scaler
model = SGDClassifier(loss='log_loss')  # Corrected loss parameter
scaler = StandardScaler()

# Initial batch for partial_fit initialization
X_init = np.array([[0, 0], [1, 1]])
y_init = np.array([0, 1])
scaler.fit(X_init)
model.partial_fit(scaler.transform(X_init), y_init, classes=[0, 1])

# Kafka consumer config
conf = {
    'bootstrap.servers': 'localhost:9092',
    'group.id': 'cdc-group',
    'auto.offset.reset': 'earliest'
}
consumer = Consumer(conf)
consumer.subscribe(['cdc-topic'])

print("Starting incremental model updates from CDC stream...")

try:
    while True:
        msg = consumer.poll(1.0)
        if msg is None or msg.error():
            continue

        data = json.loads(msg.value().decode('utf-8'))
        features = np.array([[data['feature1'], data['feature2']]])
        target = np.array([data['target']])

        features_scaled = scaler.transform(features)
        model.partial_fit(features_scaled, target)

        pred_prob = model.predict_proba(features_scaled)[0][1]
        print(f"Received data: {features.flatten()}, target: {target[0]}, predicted probability: {pred_prob:.4f}")

except KeyboardInterrupt:
    print("Stopping consumer...")

consumer.close()
