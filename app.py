import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

st.set_page_config(page_title="Mobile Price Range Predictor", page_icon="📱", layout="wide")
MODEL_PATH = Path(__file__).parent / "mobile_price_model.joblib"

st.title("📱 Mobile Phone Price Range Prediction")
st.write("Enter the phone specifications to estimate its price range.")
if not MODEL_PATH.exists():
    st.error("The trained model file was not found. Run `python train_model.py` in the project terminal first.")
    st.stop()

bundle = joblib.load(MODEL_PATH)
model = bundle["pipeline"]
features = bundle["features"]
labels = bundle["labels"]
defaults = bundle["defaults"]

st.info("RAM, battery power and pixel width are especially important. Complete all fields for the best estimate.")
with st.form("phone_specs"):
    values = {}
    left, middle, right = st.columns(3)
    columns = [left, middle, right]
    for i, feature in enumerate(features):
        col = columns[i % 3]
        default = float(defaults[feature])
        if feature in ["blue", "dual_sim", "four_g", "three_g", "touch_screen", "wifi"]:
            values[feature] = col.selectbox(feature.replace("_", " ").title(), [0, 1], index=1 if default >= 0.5 else 0,
                                            format_func=lambda x: "Yes" if x == 1 else "No")
        else:
            values[feature] = col.number_input(feature.replace("_", " ").title(), value=default, min_value=0.0, step=1.0)
    submitted = st.form_submit_button("Predict price range", type="primary")

if submitted:
    row = pd.DataFrame([[values[f] for f in features]], columns=features)
    prediction = int(model.predict(row)[0])
    probabilities = model.predict_proba(row)[0]
    st.subheader(f"Predicted price range: {labels[prediction]}")
    st.write("Probability by price range")
    st.bar_chart(pd.DataFrame({"Probability": probabilities}, index=labels))
    confidence = float(probabilities.max())
    st.metric("Model confidence", f"{confidence:.1%}")
    if confidence < 0.70:
        st.warning("Confidence is below 70%. Review this prediction manually.")
    st.caption("This model estimates a broad price category from the supplied specifications; it does not predict an exact selling price.")
