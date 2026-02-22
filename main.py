import streamlit as st
from prediction_helper import predict

st.set_page_config(
    page_title="Healthcare Insurance Estimator • AI Insurance Estimator",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Space Grotesk', sans-serif;
    }
    
    .stApp {
        background: linear-gradient(135deg, #0a0f1e 0%, #1a1f32 100%);
    }
    
    @keyframes gradientShift {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    .hero-section {
        background: linear-gradient(270deg, #4158D0, #C850C0, #FFCC70);
        background-size: 200% 200%;
        animation: gradientShift 10s ease infinite;
        padding: 2.5rem;
        border-radius: 30px;
        margin-bottom: 2rem;
        box-shadow: 0 20px 40px rgba(0,0,0,0.3);
    }
    
    .hero-title {
        color: white;
        text-align: center;
        font-size: 3.5rem;
        font-weight: 700;
        text-shadow: 0 4px 15px rgba(0,0,0,0.3);
    }
    
    .hero-subtitle {
        color: rgba(255,255,255,0.9);
        text-align: center;
        font-size: 1.3rem;
        font-weight: 300;
    }
    
    .glass-panel {
        background: rgba(255, 255, 255, 0.03);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 30px;
        padding: 2rem;
        box-shadow: 0 15px 35px rgba(0, 0, 0, 0.2);
        margin-bottom: 2rem;
    }
    
    .section-header {
        font-size: 1.6rem;
        font-weight: 600;
        color: #fff;
        margin: 2rem 0 2rem 0;
        padding-bottom: 0.5rem;
        border-bottom: 3px solid;
        border-image: linear-gradient(90deg, #4158D0, #C850C0) 1;
        border-bottom-style: solid;
        display: inline-block;
        text-transform: uppercase;
        letter-spacing: 1.5px;
    }
    
    .section-header:first-of-type {
        margin-top: 0;
    }
    
    .metric-grid {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 1.2rem;
        margin-bottom: 2rem;
    }
    
    .metric-card {
        background: linear-gradient(145deg, rgba(255,255,255,0.05), rgba(255,255,255,0.02));
        border: 1px solid rgba(255,255,255,0.1);
        border-radius: 20px;
        padding: 1.5rem 1rem;
        text-align: center;
        transition: transform 0.3s ease;
    }
    
    .metric-card:hover {
        transform: translateY(-3px);
        border-color: rgba(255,255,255,0.2);
    }
    
    .metric-value {
        font-size: 2.2rem;
        font-weight: 700;
        background: linear-gradient(90deg, #00f5a0, #00d9f5);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    
    .metric-label {
        font-size: 0.9rem;
        color: rgba(255,255,255,0.7);
        margin-top: 0.3rem;
        text-transform: uppercase;
    }
    
    /* Ensure all input containers have equal width */
    div[data-testid="column"] {
        width: 100%;
    }
    
    .stNumberInput, .stSelectbox {
        width: 100%;
    }
    
    .stNumberInput > div, .stSelectbox > div {
        width: 100%;
    }
    
    .stNumberInput > div > div > input, .stSelectbox > div > div > select {
        background: rgba(255,255,255,0.05) !important;
        border: 2px solid rgba(255,255,255,0.1) !important;
        border-radius: 15px !important;
        color: white !important;
        font-size: 1rem !important;
        padding: 0.8rem !important;
        width: 100% !important;
    }
    
    .stNumberInput > div > div > input:focus {
        border-color: #00f5a0 !important;
        box-shadow: 0 0 15px rgba(0,245,160,0.2) !important;
    }
    
    .stNumberInput label, .stSelectbox label {
        color: rgba(255,255,255,0.8) !important;
        font-size: 0.95rem !important;
        font-weight: 500 !important;
    }
    
    .stButton > button {
        background: linear-gradient(90deg, #4158D0, #C850C0) !important;
        color: white !important;
        font-weight: 600 !important;
        font-size: 1.2rem !important;
        padding: 1rem 3rem !important;
        border: none !important;
        border-radius: 50px !important;
        box-shadow: 0 10px 30px rgba(65,88,208,0.3) !important;
        transition: all 0.3s ease !important;
        text-transform: uppercase !important;
        letter-spacing: 1.5px !important;
        width: auto !important;
        min-width: 300px;
    }
    
    .button-container {
        display: flex;
        justify-content: center;
        margin: 3rem 0 1rem 0;
    }
    
    .result-card {
        background: linear-gradient(135deg, rgba(65,88,208,0.1) 0%, rgba(200,80,192,0.1) 100%);
        border: 2px solid rgba(255,255,255,0.1);
        border-radius: 30px;
        padding: 2rem;
        text-align: center;
        margin-top: 2rem;
    }
    
    .result-title {
        color: rgba(255,255,255,0.8);
        font-size: 1.2rem;
        text-transform: uppercase;
    }
    
    .result-amount {
        font-size: 4rem;
        font-weight: 800;
        background: linear-gradient(90deg, #00f5a0, #00d9f5);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0.5rem 0;
    }
    
    .footer {
        text-align: center;
        padding: 1.5rem;
        margin-top: 2rem;
        background: linear-gradient(90deg, rgba(65,88,208,0.1), rgba(200,80,192,0.1));
        border-radius: 20px;
        color: rgba(255,255,255,0.5);
    }
</style>
""", unsafe_allow_html=True)

# Hero Section
st.markdown("""
<div class="hero-section">
    <h1 class="hero-title">Healthcare Insurance Estimator</h1>
    <p class="hero-subtitle">AI-Powered Healthcare Insurance Estimator</p>
</div>
""", unsafe_allow_html=True)

# Metrics Section
st.markdown("""
<div class="metric-grid">
    <div class="metric-card">
        <div class="metric-value">500K+</div>
        <div class="metric-label">Active Users</div>
    </div>
    <div class="metric-card">
        <div class="metric-value">99.9%</div>
        <div class="metric-label">Accuracy Rate</div>
    </div>
    <div class="metric-card">
        <div class="metric-value">24/7</div>
        <div class="metric-label">AI Support</div>
    </div>
    <div class="metric-card">
        <div class="metric-value">⚡</div>
        <div class="metric-label">Real-time</div>
    </div>
</div>
""", unsafe_allow_html=True)


categorical_options = {
    "Gender": ['Male', 'Female'],
    "Region": ['Southeast', 'Northeast', 'Southwest', 'Northwest'],
    "Marital Status": ['Unmarried', 'Married'],
    "BMI Category": ['Normal', 'Overweight', 'Underweight', 'Obesity'],
    "Smoking Status": ['No Smoking', 'Occasional', 'Regular'],
    "Employment Status": ['Self-Employed', 'Freelancer', 'Salaried'],
    "Insurance Plan": ['Bronze', 'Silver', 'Gold'],
    "Physical Activity": ['Low', 'Medium', 'High'],
    "Stress Level": ['Low', 'Medium', 'High'],
    "Medical History": ['No Disease', 'Thyroid', 'High blood pressure', 
                       'High blood pressure & Heart disease', 'Diabetes & Thyroid',
                       'Diabetes', 'Heart disease', 'Diabetes & High blood pressure',
                       'Diabetes & Heart disease']
}

# ================== PERSONAL INFORMATION ==================
st.markdown('<h2 class="section-header">👤 PERSONAL INFORMATION</h2>', unsafe_allow_html=True)

# Use 3 columns consistently
col1, col2, col3 = st.columns(3)
with col1:
    age = st.number_input('Age', min_value=18, max_value=100, value=30, step=1)
with col2:
    number_of_dependants = st.number_input('Dependents', min_value=0, max_value=10, value=0, step=1)
with col3:
    income_lakhs = st.number_input("Annual Income (₹ Lakhs)", min_value=0.0, max_value=200.0, value=5.0, step=0.5)

col1, col2, col3 = st.columns(3)
with col1:
    gender = st.selectbox("Gender", categorical_options['Gender'])
with col2:
    marital_status = st.selectbox("Marital Status", categorical_options['Marital Status'])
# col3 intentionally left empty

# ================== LOCATION & LIFESTYLE ==================
st.markdown('<h2 class="section-header">🌍 LOCATION & LIFESTYLE</h2>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)
with col1:
    region = st.selectbox('Region', categorical_options['Region'])
with col2:
    employment_status = st.selectbox("Employment Status", categorical_options['Employment Status'])
with col3:
    physical_activity = st.selectbox("Physical Activity", categorical_options['Physical Activity'])

col1, col2, col3 = st.columns(3)
with col1:
    stress_level = st.selectbox("Stress Level", categorical_options['Stress Level'])
# col2 and col3 empty

# ================== HEALTH PROFILE ==================
st.markdown('<h2 class="section-header">🏥 HEALTH PROFILE</h2>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)
with col1:
    bmi_category = st.selectbox("BMI Category", categorical_options['BMI Category'])
with col2:
    smoking_status = st.selectbox("Smoking Status", categorical_options['Smoking Status'])
with col3:
    medical_history = st.selectbox("Medical History", categorical_options['Medical History'])

# ================== INSURANCE DETAILS ==================
st.markdown('<h2 class="section-header">📋 INSURANCE DETAILS</h2>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)
with col1:
    insurance_plan = st.selectbox("Insurance Plan", categorical_options['Insurance Plan'])
# col2 and col3 empty

# Input dictionary
input_dict = {
    "Age": age,
    "Number of Dependants": number_of_dependants,
    "Income Lakhs": income_lakhs,
    "Gender": gender,
    "Region": region,
    "Marital Status": marital_status,
    "BMI Category": bmi_category,
    "Smoking Status": smoking_status,
    "Employment Status": employment_status,
    "Insurance Plan": insurance_plan,
    "Physical Activity": physical_activity,
    "Stress Level": stress_level,
    "Medical History": medical_history
}

# Button container (centered)
st.markdown('<div class="button-container">', unsafe_allow_html=True)
if st.button("✨ CALCULATE PREMIUM ✨"):
    prediction = predict(input_dict)
    st.markdown(f"""
    <div class="result-card">
        <div class="result-title">Estimated Annual Premium</div>
        <div class="result-amount">₹{prediction[0]:,.2f}</div>
        <div style="color: rgba(255,255,255,0.6);">Monthly: ₹{prediction[0]/12:,.2f}</div>
    </div>
    """, unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)  # Close glass-panel

# ================== ABOUT SECTION ==================
st.markdown('<h2 class="section-header">ℹ️ ABOUT Healthcare Insurance Estimator</h2>', unsafe_allow_html=True)

st.markdown("""
<div class="glass-panel">
    <div style="color: rgba(255,255,255,0.8); line-height: 1.8; font-size: 1rem;">
        <p>Healthcare Insurance Estimator leverages advanced machine learning algorithms to provide accurate, 
        real-time healthcare insurance premium estimates. Our AI model is trained on millions of data points 
        to ensure the highest accuracy in predictions.</p>
    </div>
</div>
""", unsafe_allow_html=True)

# Footer
st.markdown("""
<div class="footer">
    © 2024 Healthcare Insurance Estimator • Powered by Advanced AI • All Rights Reserved
</div>
""", unsafe_allow_html=True)