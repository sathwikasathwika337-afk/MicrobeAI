import streamlit as st
from PIL import Image
from firebase_config import firebase_config
from utils.authentication import sign_up, sign_in
from utils.chatbot import get_answer
from utils.image_classifier import predict_image, model_available
import pandas as pd

st.set_page_config(page_title="MicrobeAI", page_icon="🦠", layout="wide")

st.markdown("""
<style>
.stApp {background: linear-gradient(135deg,#f5f3ff 0%,#ecfeff 55%,#fff7ed 100%);}
.block-container {padding-top: 2rem; max-width: 1200px;}
.hero {padding: 1.5rem 1.8rem; border-radius: 24px; background: linear-gradient(110deg,#4338ca,#0891b2); color:white; margin-bottom:1rem;}
.hero h1 {color:white; font-size:2.5rem;}
div[data-testid="stMetric"] {background:white; padding:16px; border-radius:16px; border:1px solid #e5e7eb;}
.card {background:white; padding:18px; border-radius:18px; border:1px solid #e5e7eb; margin-bottom:12px;}
</style>
""", unsafe_allow_html=True)

if "user" not in st.session_state:
    st.session_state.user = None

def auth_screen():
    st.markdown('<div class="hero"><h1>🦠 MicrobeAI</h1><p>Your interactive microbiology learning and image classification lab.</p></div>', unsafe_allow_html=True)
    tab1, tab2 = st.tabs(["Login", "Create account"])
    with tab1:
        email = st.text_input("Email address", key="login_email")
        password = st.text_input("Password", type="password", key="login_password")
        if st.button("Login", type="primary", use_container_width=True):
            if not email or not password:
                st.error("Enter both email and password.")
            else:
                result, status = sign_in(email, password, firebase_config["apiKey"])
                if status == 200 and result.get("idToken"):
                    st.session_state.user = {"email": result.get("email", email), "token": result["idToken"]}
                    st.rerun()
                else:
                    st.error(result.get("error", {}).get("message", "Login failed. Check your details."))
    with tab2:
        new_email = st.text_input("Email address", key="signup_email")
        new_password = st.text_input("Password (at least 6 characters)", type="password", key="signup_password")
        if st.button("Create account", type="primary", use_container_width=True):
            if not new_email or len(new_password) < 6:
                st.error("Enter a valid email and a password of at least 6 characters.")
            else:
                result, status = sign_up(new_email, new_password, firebase_config["apiKey"])
                if status == 200 and result.get("idToken"):
                    st.session_state.user = {"email": result.get("email", new_email), "token": result["idToken"]}
                    st.success("Account created!")
                    st.rerun()
                else:
                    st.error(result.get("error", {}).get("message", "Sign-up failed."))
    st.caption("Authentication uses Firebase Email/Password. No Google login button is included.")

if not st.session_state.user:
    auth_screen()
    st.stop()

with st.sidebar:
    st.title("🦠 MicrobeAI")
    st.caption(st.session_state.user["email"])
    page = st.radio("Navigate", ["Dashboard", "AI Image Lab", "MicrobeBot", "Compare Organisms", "Learning Hub", "About"])
    if st.button("Logout", use_container_width=True):
        st.session_state.user = None
        st.rerun()

st.markdown('<div class="hero"><h1>MicrobeAI</h1><p>Explore microorganisms, learn microbiology, and classify microscope images.</p></div>', unsafe_allow_html=True)

if page == "Dashboard":
    st.subheader("Welcome to your microbiology lab")
    a,b,c = st.columns(3)
    a.metric("Organism groups", "3")
    b.metric("Learning modules", "4")
    c.metric("CNN model", "Ready" if model_available() else "Not trained yet")
    st.markdown('<div class="card"><h3>Start exploring</h3><p>Use AI Image Lab to classify an image after training the CNN, ask MicrobeBot a question, or compare organism groups.</p></div>', unsafe_allow_html=True)
    if not model_available():
        st.info("CNN code is included. Add labelled images to the dataset folders and run `python train_model.py` to create the model.")

elif page == "AI Image Lab":
    st.subheader("🔬 AI Image Lab")
    st.write("Upload a microscope image. The trained CNN will predict one of the supported classes.")
    uploaded = st.file_uploader("Upload an image", type=["jpg","jpeg","png"])
    if uploaded:
        image = Image.open(uploaded).convert("RGB")
        st.image(image, caption="Uploaded image", use_container_width=True)
        if st.button("Classify image", type="primary"):
            if not model_available():
                st.warning("A trained CNN model is not available yet. Add dataset images and run `python train_model.py` first.")
            else:
                with st.spinner("Analysing image..."):
                    try:
                        label, confidence = predict_image(image)
                        st.success(f"Prediction: {label}")
                        st.metric("Model confidence", f"{confidence:.1%}")
                        st.caption("This is a model prediction, not a laboratory diagnosis.")
                    except Exception as e:
                        st.error(f"Prediction failed: {e}")

elif page == "MicrobeBot":
    st.subheader("🤖 MicrobeBot")
    if "chat" not in st.session_state: st.session_state.chat = []
    for item in st.session_state.chat:
        with st.chat_message(item["role"]): st.markdown(item["content"])
    question = st.chat_input("Ask about bacteria, fungi, or protozoa...")
    if question:
        st.session_state.chat.append({"role":"user","content":question})
        answer = get_answer(question)
        st.session_state.chat.append({"role":"assistant","content":answer})
        st.rerun()

elif page == "Compare Organisms":
    st.subheader("🧫 Compare microorganism groups")
    df = pd.DataFrame([
        ["Cell type","Prokaryotic","Eukaryotic","Eukaryotic"],
        ["Typical organization","Unicellular","Unicellular or multicellular","Mostly unicellular"],
        ["Examples","E. coli, Lactobacillus","Yeast, Aspergillus","Amoeba, Paramecium"],
        ["Cell wall","Usually present; peptidoglycan","Chitin in many fungi","Varies; generally absent in protozoa"],
    ], columns=["Feature","Bacteria","Fungi","Protozoa"])
    st.dataframe(df, use_container_width=True, hide_index=True)

elif page == "Learning Hub":
    st.subheader("📚 Learning Hub")
    topics = {
        "Bacteria":"Bacteria are microscopic single-celled prokaryotes. They lack a membrane-bound nucleus.",
        "Fungi":"Fungi are eukaryotes. They include yeasts, molds, and mushrooms; many have chitin-containing cell walls.",
        "Protozoa":"Protozoa are a diverse group of mostly unicellular eukaryotic organisms, often found in water or host environments.",
        "Microscopy":"Microscopy uses lenses and illumination to magnify small specimens. Image quality and staining affect interpretation."
    }
    for title, body in topics.items():
        with st.expander(title): st.write(body)

elif page == "About":
    st.subheader("About MicrobeAI")
    st.write("MicrobeAI is an educational microbiology prototype combining Firebase email/password authentication, learning resources, a rule-based educational chatbot, and an image-classification pipeline.")
    st.warning("CNN predictions require a labelled dataset and a successfully trained model. The app does not invent predictions when the model is missing.")
