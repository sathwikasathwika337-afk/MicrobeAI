# MicrobeAI

Streamlit educational microbiology prototype with Firebase Email/Password authentication, MicrobeBot, learning content, comparison table, and a CNN image-classification pipeline.

## 1. Setup
```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
pip install -r requirements.txt
```

## 2. Firebase
In Firebase Console, enable Authentication > Sign-in method > Email/Password.
Copy your Firebase Web App `apiKey`, `authDomain`, and `projectId` into `firebase_config.py`.
Never place a Firebase service-account private key in this project.

## 3. Add CNN dataset
Put labelled microscope images in:
```text
dataset/
  Bacteria/
  Fungi/
  Protozoa/
```
Each class folder must contain images. Use a sufficiently large, balanced, correctly labelled dataset for meaningful results.

## 4. Train CNN
```bash
python train_model.py
```
This creates `model/microbe_cnn.keras` and `model/class_names.txt`. The model folder is gitignored by default because model files can be large. For deployment, upload the model using an appropriate model hosting/storage approach or remove `model/` from `.gitignore` only if the file is small enough for your hosting limits.

## 5. Run app
```bash
streamlit run app.py
```

## Important
The CNN pipeline is implemented, but a trained model cannot be supplied without a labelled dataset and training run. Until then, Image Lab explicitly reports that the model is unavailable rather than making fake predictions. Predictions are educational outputs, not clinical or laboratory diagnoses.
