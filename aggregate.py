import os
import numpy as np
from tensorflow.keras.models import load_model
from tensorflow_privacy.privacy.optimizers.dp_optimizer_keras import DPKerasAdamOptimizer
from cnn_model import build_model  

NODE_DIRS = ['../nodeB', '../nodeC']
MODEL_FILENAME = 'model_best.h5'  
OUTPUT_MODEL = 'global_model.h5'
NUM_NODES = len(NODE_DIRS)

# === Load weights from each node ===
weights_list = []

for i in range(NUM_NODES):
    path = os.path.join(NODE_DIRS[i], MODEL_FILENAME)

    if not os.path.exists(path):
        raise FileNotFoundError(f"❌ Model not found: {path}")

    print(f"🔄 Loading model from {path} ...")
    model = load_model(path, compile=False)

    weights_list.append(model.get_weights())
    print(f"✅ Loaded model from: {path}")

# === FedAvg: Layer-wise average of weights ===
print("📊 Averaging weights using FedAvg ...")
avg_weights = []
for weights in zip(*weights_list):
    avg = np.mean(weights, axis=0)
    avg_weights.append(avg)

# === Load base model and assign averaged weights ===
global_model = build_model()
global_model.set_weights(avg_weights)

# === Save global model ===
global_model.save(OUTPUT_MODEL)
print(f"✅ Global model saved as: {OUTPUT_MODEL}")
