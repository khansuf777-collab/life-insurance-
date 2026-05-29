# =========================================
# app.py (Life Insurance Approval + Premium Predictor - Ultimate Premium UI)
# =========================================

import streamlit as st
import joblib
import numpy as np

# -------------------------------
# PAGE CONFIG
# -------------------------------
st.set_page_config(
    page_title="Life Insurance Predictor Pro",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# -------------------------------
# CUSTOM CSS
# -------------------------------
st.markdown("""
<style>

/* Global Background */
.stApp {
    background: linear-gradient(-45deg, #141e30, #243b55, #1d4350, #0f2027);
    background-size: 400% 400%;
    animation: gradientBG 18s ease infinite;
    color: white;
}

/* Floating Glow Overlay */
.stApp::before {
    content: "";
    position: fixed;
    top: -50%;
    left: -50%;
    width: 200%;
    height: 200%;
    background: radial-gradient(circle, rgba(0,198,255,0.08) 0%, rgba(0,0,0,0) 60%);
    animation: rotateGlow 20s linear infinite;
    z-index: -1;
}

@keyframes rotateGlow {
    from { transform: rotate(0deg); }
    to { transform: rotate(360deg); }
}

@keyframes gradientBG {
    0% {background-position: 0% 50%;}
    50% {background-position: 100% 50%;}
    100% {background-position: 0% 50%;}
}

/* Hide Header/Footer */
header, footer {
    visibility: hidden;
}

/* Main Container */
.block-container {
    max-width: 1350px;
    padding-top: 1rem;
}

/* HERO SECTION */
.hero-section {
    width: 100%;
    height: 340px;
    background: linear-gradient(rgba(0,0,0,0.45), rgba(0,0,0,0.65)),
                url('https://images.unsplash.com/photo-1450101499163-c8848c66ca85?auto=format&fit=crop&w=1600&q=80');
    background-size: cover;
    background-position: center;
    border-radius: 30px;
    margin-bottom: 35px;
    display: flex;
    align-items: center;
    justify-content: center;
    box-shadow: 0 12px 40px rgba(0,0,0,0.35);
}

.hero-overlay {
    text-align: center;
    padding: 30px;
}

.hero-title {
    font-size: 3.5rem !important;
    color: white !important;
    font-weight: 900 !important;
    text-shadow: 0 0 15px rgba(255,255,255,0.4);
}

.hero-subtitle {
    font-size: 1.2rem;
    color: #dff6ff;
    max-width: 850px;
    margin: auto;
}

/* Feature Cards */
.feature-container {
    display: flex;
    gap: 25px;
    margin-bottom: 35px;
}

.feature-card {
    flex: 1;
    background: rgba(255,255,255,0.10);
    backdrop-filter: blur(18px);
    padding: 30px 20px;
    border-radius: 25px;
    text-align: center;
    box-shadow: 0 8px 25px rgba(0,0,0,0.25);
    transition: all 0.4s ease;
    border: 1px solid rgba(255,255,255,0.15);
}

.feature-card:hover {
    transform: translateY(-10px);
    box-shadow: 0 18px 40px rgba(0,198,255,0.25);
}

.feature-icon {
    font-size: 3rem;
    margin-bottom: 15px;
}

.feature-title {
    font-size: 1.5rem;
    font-weight: bold;
    color: white;
    margin-bottom: 10px;
}

.feature-desc {
    color: #d9faff;
    line-height: 1.6;
    font-size: 1rem;
}

/* Form Box */
.form-container {
    background: rgba(255,255,255,0.10);
    backdrop-filter: blur(18px);
    padding: 35px;
    border-radius: 30px;
    box-shadow: 0 8px 35px rgba(0,0,0,0.25);
    margin-top: 20px;
}

/* Inputs */
label {
    color: white !important;
    font-weight: 600 !important;
}

/* Button */
.stButton>button {
    width: 100%;
    height: 3.5em;
    border: none;
    border-radius: 15px;
    background: linear-gradient(90deg, #00c6ff, #0072ff);
    color: white;
    font-size: 20px;
    font-weight: bold;
    transition: all 0.4s ease;
}

.stButton>button:hover {
    transform: scale(1.03);
    box-shadow: 0 12px 35px rgba(0,198,255,0.5);
}

/* Result Box */
.result-container {
    background: rgba(255,255,255,0.12);
    backdrop-filter: blur(18px);
    border-radius: 25px;
    padding: 35px;
    margin-top: 30px;
    text-align: center;
    border: 1px solid rgba(255,255,255,0.15);
    box-shadow: 0 10px 40px rgba(0,0,0,0.3);
}

.result-container:hover {
    transform: translateY(-5px);
    transition: 0.4s ease;
}

.approved {
    color: #00ffae;
    font-size: 2.8rem;
    font-weight: 900;
}

.rejected {
    color: #ff4b5c;
    font-size: 2.8rem;
    font-weight: 900;
}

.premium-value {
    color: white;
    font-size: 2.5rem;
    font-weight: bold;
}

/* Responsive */
@media(max-width: 900px) {
    .feature-container {
        flex-direction: column;
    }

    .hero-title {
        font-size: 2.2rem !important;
    }
}
</style>
""", unsafe_allow_html=True)

# -------------------------------
# MODEL LOADING
# -------------------------------
@st.cache_resource
def load_model():
    return joblib.load("model.pkl")

try:
    model = load_model()
except Exception as e:
    st.error(f"Error loading model.pkl: {e}")
    st.stop()

# -------------------------------
# HERO SECTION
# -------------------------------
st.markdown("""
<div class="hero-section">
    <div class="hero-overlay">
        <h1 class="hero-title">🛡️ Secure Your Future with Smart Life Insurance</h1>
        <p class="hero-subtitle">
            AI-powered approval prediction with premium estimation and personalized risk analysis.
        </p>
    </div>
</div>
""", unsafe_allow_html=True)



# -------------------------------
# FORM SECTION
# -------------------------------


st.subheader("📋 Enter Your Details")

col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Age", 18, 80, 30)
    bmi = st.number_input("BMI", 10.0, 50.0, 24.5, step=0.1)
    income = st.number_input("Annual Income (₹)", 100000, 5000000, 500000, step=50000)
    Sleep_Hours = st.selectbox("Sleep Hours", ["5", "6", "7","8","9","10"])

with col2:
    sex_label = st.selectbox("Gender", ["Male", "Female"])
    smoker_label = st.selectbox("Smoker", ["No", "Yes"])
    occupation_label = st.selectbox("Occupation Risk", ["Low", "Medium", "High"])
    blood_pressure = st.selectbox("Blood Pressure", ["Low", "Normal", "High"])

# -------------------------------
# FEATURE ENGINEERING
# -------------------------------
sex = 1 if sex_label == "Male" else 0
smoker = 1 if smoker_label == "Yes" else 0

if bmi < 18.5:
    bmi_cat = 0
elif bmi < 25:
    bmi_cat = 1
elif bmi < 30:
    bmi_cat = 2
else:
    bmi_cat = 3

occupation_risk = {"Low": 0, "Medium": 1, "High": 2}[occupation_label]

risk_score = age * 0.3 + bmi * 0.5 + smoker * 25 + occupation_risk * 15

# -------------------------------
# PREDICTION
# -------------------------------
if st.button("Predict Approval & Premium"):

    features = np.array([[age, bmi, bmi_cat, smoker, sex, income, occupation_risk, risk_score]])
    prediction = model.predict(features)[0]

    # Approval Logic
    if risk_score < 60:
        approval = "Approved ✅"
        status_class = "approved"
    else:
        approval = "Rejected ❌"
        status_class = "rejected"

    # Premium Logic
    base_premium = 5000
    premium = (
        base_premium
        + (age * 250)
        + (bmi * 150)
        + (smoker * 12000)
        + (occupation_risk * 5000)
    )

    if income > 1000000:
        premium *= 1.10
    elif income < 300000:
        premium *= 0.95

    premium = max(5000, premium)

    # Result Display
    st.markdown(f"""
    <div class="result-container">
        <p style="font-size:18px;">Application Status</p>
        <div class="{status_class}">{approval}</div>
        <hr>
        <p style="font-size:18px;">Estimated Annual Premium</p>
        <div class="premium-value">₹ {premium:,.2f}</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# -------------------------------
# FOOTER
# -------------------------------
st.divider()
st.caption("Advanced AI-driven life insurance approval and premium prediction system.")
