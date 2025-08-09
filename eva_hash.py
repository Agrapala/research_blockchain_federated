import tensorflow as tf
import numpy as np
import hashlib
import json
from tensorflow.keras.models import load_model

# === Step 1: Load Global Model ===
model_path = "global_model.h5"
model = load_model(model_path)

# === Step 2: Load Validation Dataset ===
# NOTE: Replace this dummy data with your actual validation set
X_val = np.random.rand(50, 128, 128, 1)
y_val = np.random.randint(0, 2, 50)

model.compile(optimizer='adam',
              loss='binary_crossentropy',
              metrics=['accuracy', tf.keras.metrics.AUC()])

results = model.evaluate(X_val, y_val, verbose=0)
accuracy = results[1]  # results[1] = accuracy

# === Step 3: Score Calculation ===
score = round(accuracy * 100, 2)  # E.g., 0.915 → 91.5

# === Step 4: Generate SHA-256 Hash ===
with open(model_path, "rb") as f:
    model_bytes = f.read()
    model_hash = hashlib.sha256(model_bytes).hexdigest()

# === Step 5: Output Metadata ===
metadata = {
    "model_hash": model_hash,
    "score": score
}

# Print for your logs
print("✅ Model evaluated")
print("🔢 Accuracy Score:", score)
print("🔐 SHA-256 Hash:", model_hash)
print("📦 PoCL Metadata:", json.dumps(metadata, indent=2))

# === Optional: Save to JSON file ===
with open("model_metadata.json", "w") as outfile:
    json.dump(metadata, outfile)
