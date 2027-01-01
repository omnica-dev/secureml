"""
app.py
------
Streamlit dashboard for SecureML.
"""

import streamlit as st
import pandas as pd
from src.models.example_model import load_model, train_example_model
from src.security_tests.adversarial import fgsm_attack, evaluate_adversarial_accuracy
from src.security_tests.privacy import add_laplace_noise
from dashboard.components.charts import plot_accuracy_bar

st.set_page_config(page_title="SecureML Dashboard", layout="centered")
st.title("SecureML – AI Security & Privacy Dashboard")
st.markdown("Test model robustness against adversarial attacks and privacy-preserving noise.")

# Load or train model
try:
    model = load_model()
    st.success("Model loaded successfully!")
except:
    st.info("Training example model...")
    model = train_example_model()
    st.success("Model trained and loaded!")

# Load data
data = pd.read_csv('src/data/synthetic_data.csv')
X = data.drop('target', axis=1)
y = data['target']

# Tabs
tab1, tab2 = st.tabs(["Adversarial Test", "Privacy Noise"])

with tab1:
    st.subheader("FGSM Adversarial Attack")
    epsilon_adv = st.slider("Epsilon (attack magnitude)", 0.0, 1.0, 0.1, 0.01)
    adv_acc = evaluate_adversarial_accuracy(model, X, y, fgsm_attack, epsilon=epsilon_adv)
    st.write(f"Accuracy under adversarial attack: {adv_acc:.2f}")

with tab2:
    st.subheader("Privacy-Preserving Laplace Noise")
    epsilon_priv = st.slider("Epsilon (privacy level)", 0.1, 5.0, 1.0, 0.1)
    X_noisy = add_laplace_noise(X, epsilon_priv)
    noisy_acc = model.score(X_noisy, y)
    st.write(f"Accuracy under privacy-preserving noise: {noisy_acc:.2f}")

# Plot chart
metric_dict = {
    "Adversarial": adv_acc,
    "Privacy Noise": noisy_acc
}
chart = plot_accuracy_bar(metric_dict)
st.altair_chart(chart, use_container_width=True)

# Raw data
with st.expander("Show Raw Data"):
    st.dataframe(data)
