from pathlib import Path
import numpy as np

MODEL_PATH = Path(__file__).resolve().parents[1] / "model" / "microbe_cnn.keras"
CLASS_NAMES_PATH = Path(__file__).resolve().parents[1] / "model" / "class_names.txt"
IMG_SIZE = (180, 180)

def model_available():
    return MODEL_PATH.exists() and CLASS_NAMES_PATH.exists()

def predict_image(image):
    if not model_available():
        raise RuntimeError("Trained model files are missing. Run train_model.py.")
    import tensorflow as tf
    model = tf.keras.models.load_model(MODEL_PATH)
    class_names = CLASS_NAMES_PATH.read_text(encoding="utf-8").splitlines()
    img = image.convert("RGB").resize(IMG_SIZE)
    arr = np.asarray(img, dtype=np.float32) / 255.0
    probs = model.predict(np.expand_dims(arr, axis=0), verbose=0)[0]
    idx = int(np.argmax(probs))
    return class_names[idx], float(probs[idx])
