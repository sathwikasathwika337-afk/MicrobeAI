from pathlib import Path
import requests
import numpy as np

BASE_DIR = Path(__file__).resolve().parent
MODEL_DIR = BASE_DIR / "model"

MODEL_PATH = MODEL_DIR / "microbe_cnn.keras"
CLASS_NAMES_PATH = MODEL_DIR / "class_names.txt"

MODEL_URL = "https://github.com/sathwikasathwika337-afk/MicrobeAI/releases/download/v1.0/microbe_cnn.keras"
CLASS_NAMES_URL = "https://github.com/sathwikasathwika337-afk/MicrobeAI/releases/download/v1.0/class_names.txt"

IMG_SIZE = (180, 180)


def download_file(url, destination):
    if destination.exists():
        return

    response = requests.get(url, timeout=120)
    response.raise_for_status()

    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(response.content)


def model_available():
    try:
        download_file(MODEL_URL, MODEL_PATH)
        download_file(CLASS_NAMES_URL, CLASS_NAMES_PATH)
        return True
    except Exception:
        return False


def predict_image(image):
    if not model_available():
        raise RuntimeError("Could not download the trained model.")

    import tensorflow as tf

    model = tf.keras.models.load_model(MODEL_PATH)
    class_names = CLASS_NAMES_PATH.read_text(
        encoding="utf-8"
    ).splitlines()

    img = image.convert("RGB").resize(IMG_SIZE)
    arr = np.asarray(img, dtype=np.float32) / 255.0

    probs = model.predict(
        np.expand_dims(arr, axis=0),
        verbose=0
    )[0]

    index = int(np.argmax(probs))

    return class_names[index], float(probs[index])
