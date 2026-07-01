import streamlit as st
import pandas as pd
import joblib


# ---------------- Load files ----------------
model = joblib.load("crop_yield_model.pkl")
crop_encoder = joblib.load("crop_encoder.pkl")
season_encoder = joblib.load("season_encoder.pkl")
state_encoder = joblib.load("state_encoder.pkl")

# ---------------- Page Config ----------------
# st.set_page_config(
#     page_title="AgriYield AI",
#     page_icon="🌾",
#     layout="wide"
# )

# # ---------------- CSS ----------------
# st.markdown("""
# <style>
# .stApp{
#     background-color:#0E1117;
# }

# h1{
#     color:#4CAF50 !important;
#     text-align:center;
#     font-size:50px !important;
# }

# p{
#     color:white;
#     text-align:center;
#     font-size:18px;
# }

# label{
#     color:white !important;
#     font-weight:bold;
# }

# .stButton > button{
#     background-color:#4CAF50;
#     color:white;
#     border:none;
#     border-radius:8px;
#     height:50px;
#     width:220px;
#     font-size:18px;
#     font-weight:bold;
# }

# .result-box{
#     background-color:#dff0d8;
#     color:#2e7d32;
#     padding:25px;
#     border-radius:15px;
#     text-align:center;
#     font-size:28px;
#     font-weight:bold;
#     margin-top:25px;
# }
# </style>
# """, unsafe_allow_html=True)

st.markdown("""
<style>

/* Entire app background */
.stApp{
    background: linear-gradient(
        135deg,
        #1B5E20 0%,
        #2E7D32 25%,
        #388E3C 50%,
        #43A047 75%,
        #66BB6A 100%
    );
}

/* Main title */
h1{
    color: #F1F8E9 !important;
    text-align:center;
    font-size:58px !important;
    font-weight:800 !important;
    text-shadow: 2px 2px 8px rgba(0,0,0,0.35);
}

/* Description */
p{
    color:#F8FFF8;
    text-align:center;
    font-size:20px;
    font-weight:500;
}

/* Labels */
label{
    color:#FFFFFF !important;
    font-weight:bold !important;
    font-size:16px !important;
}

/* Input boxes */
.stNumberInput input{
    background-color:#F1F8E9 !important;
    color:#1B5E20 !important;
    border-radius:12px !important;
    border:2px solid #81C784 !important;
}

/* Select boxes */
.stSelectbox div[data-baseweb="select"]{
    background-color:#F1F8E9 !important;
    color:#1B5E20 !important;
    border-radius:12px !important;
}

/* Input Preview heading */
h3{
    color:#F1F8E9 !important;
}

/* Dataframe */
[data-testid="stDataFrame"]{
    background-color: rgba(255,255,255,0.90);
    border-radius:15px;
    padding:10px;
}

/* Button */
.stButton > button{
    background: linear-gradient(
        135deg,
        #0D47A1,
        #1976D2
    );
    color:white !important;
    border:none;
    border-radius:14px;
    height:55px;
    width:260px;
    font-size:18px;
    font-weight:bold;
    box-shadow:0px 6px 20px rgba(0,0,0,0.25);
}

.stButton > button:hover{
    background: linear-gradient(
        135deg,
        #1565C0,
        #42A5F5
    );
    color:white !important;
}

/* Prediction Result Card */
.result-box{
    background: linear-gradient(
        135deg,
        #E8F5E9,
        #C8E6C9
    );
    color:#1B5E20;
    padding:30px;
    border-radius:20px;
    text-align:center;
    font-size:32px;
    font-weight:bold;
    margin-top:25px;
    box-shadow:0px 8px 24px rgba(0,0,0,0.25);
}

/* Recommendation Cards */

.rec-card{
    padding:18px 25px;
    margin:15px 0;
    border-radius:15px;
    font-size:18px;
    font-weight:600;
    box-shadow:0px 4px 12px rgba(0,0,0,0.15);
}

.rec-success{
    background: linear-gradient(135deg,#d4edda,#c3e6cb);
    color:#155724;
    border-left:8px solid #28a745;
}

.rec-info{
    background: linear-gradient(135deg,#d1ecf1,#bee5eb);
    color:#0c5460;
    border-left:8px solid #17a2b8;
}

.rec-warning{
    background: linear-gradient(135deg,#fff3cd,#ffe8a1);
    color:#856404;
    border-left:8px solid #ffc107;
}

.rec-danger{
    background: linear-gradient(135deg,#f8d7da,#f5c6cb);
    color:#721c24;
    border-left:8px solid #dc3545;
}

</style>
""", unsafe_allow_html=True)

# ---------------- Header ----------------
st.markdown("<h1>🌾 AgriYield AI</h1>", unsafe_allow_html=True)

st.markdown("""
<p>
Predict crop yield using soil health, weather conditions and fertilizer information.
</p>
""", unsafe_allow_html=True)

st.write("")

# ---------------- Dropdowns ----------------
col1, col2 = st.columns(2)

with col1:
    crop = st.selectbox("Crop", list(crop_encoder.classes_))

with col2:
    state = st.selectbox("State", list(state_encoder.classes_))

# ---------------- Row 2 ----------------
col1, col2, col3 = st.columns(3)

with col1:
    area = st.number_input("Area (hectares)", min_value=0.0)

with col2:
    fertilizer = st.number_input("Fertilizer (kg/ha)", min_value=0.0)

with col3:
    pesticide = st.number_input("Pesticide (kg/ha)", min_value=0.0)

# ---------------- Row 3 ----------------
col1, col2, col3 = st.columns(3)

with col1:
    temp = st.number_input("Average Temperature (°C)")

with col2:
    rainfall = st.number_input("Total Rainfall (mm)")

with col3:
    humidity = st.number_input("Average Humidity (%)")

# ---------------- Row 4 ----------------
col1, col2, col3, col4 = st.columns(4)

with col1:
   N = st.number_input(
    "Nitrogen (N kg/ha)",
    min_value=0.0,
    value=75.0,
    step=5.0
 )
with col2:
   P = st.number_input(
    "Phosphorus (P kg/ha)",
    min_value=0.0,
    value=45.0,
    step=5.0
)

with col3:
   
  K = st.number_input(
    "Potassium (K kg/ha)",
    min_value=0.0,
    value=50.0,
    step=5.0
)

with col4:
    pH = st.number_input("Soil pH", value=7.0)

# ---------------- Row 5 ----------------
col1, col2 = st.columns(2)

with col1:
    season = st.selectbox("Season", list(season_encoder.classes_))

with col2:
    year = st.number_input(
        "Year",
        min_value=1997,
        max_value=2035,
        value=2025
    )

# ---------------- Input Preview ----------------
input_data = pd.DataFrame({
    "crop":[crop],
    "state":[state],
    "season":[season],
    "year":[year],
    "area":[area],
    "fertilizer":[fertilizer],
    "pesticide":[pesticide],
    "avg_temp_c":[temp],
    "total_rainfall_mm":[rainfall],
    "avg_humidity_percent":[humidity],
    "N":[N],
    "P":[P],
    "K":[K],
    "pH":[pH]
})

st.subheader("📋 Input Data Preview")
st.dataframe(input_data, use_container_width=True)

# ---------------- Prediction ----------------
# ---------------- Prediction ----------------
col1, col2, col3 = st.columns([1,2,1])

with col1:
    predict = st.button("🌱 Predict Crop Yield")

if predict:

    encoded_data = pd.DataFrame({
        "crop":[crop_encoder.transform([crop])[0]],
        "year":[year],
        "season":[season_encoder.transform([season])[0]],
        "state":[state_encoder.transform([state])[0]],
        "area":[area],
        "fertilizer":[fertilizer],
        "pesticide":[pesticide],
        "avg_temp_c":[temp],
        "total_rainfall_mm":[rainfall],
        "avg_humidity_percent":[humidity],
        "N":[N],
        "P":[P],
        "K":[K],
        "pH":[pH]
    })

    prediction = model.predict(encoded_data)

     # Prediction Card
    st.markdown(
        f"""
        <div class='result-box'>
        🌱 Predicted Crop Yield:<br><br>
        {prediction[0]:.2f} q/ha
        </div>
        """,
        unsafe_allow_html=True
    )

    # ---------------- Recommendations ----------------
    st.markdown("---")
    st.subheader("📋 Recommendations")

    # Nitrogen
    if N < 50:
        st.markdown("""
        <div class="rec-card rec-warning">
        🌱 Nitrogen level is low. Consider using nitrogen-rich fertilizers such as Urea.
        </div>
        """, unsafe_allow_html=True)

    # Phosphorus
    if P < 30:
        st.markdown("""
        <div class="rec-card rec-warning">
        🧪 Phosphorus level is low. Consider applying DAP fertilizer.
        </div>
        """, unsafe_allow_html=True)

    # Potassium
    if K < 40:
        st.markdown("""
        <div class="rec-card rec-warning">
        🌾 Potassium level is low. Potash fertilizers can improve crop resistance.
        </div>
        """, unsafe_allow_html=True)

    # pH
    if pH < 6:
        st.markdown("""
        <div class="rec-card rec-info">
        🧫 Soil is acidic. Adding lime may improve soil quality.
        </div>
        """, unsafe_allow_html=True)

    elif pH > 8:
        st.markdown("""
        <div class="rec-card rec-info">
        🧫 Soil is alkaline. Gypsum treatment may help.
        </div>
        """, unsafe_allow_html=True)

    else:
        st.markdown("""
        <div class="rec-card rec-success">
        ✅ Soil pH is within the optimal range.
        </div>
        """, unsafe_allow_html=True)

    # Rainfall
    if rainfall < 500:
        st.markdown("""
        <div class="rec-card rec-info">
        💧 Rainfall is low. Additional irrigation may be beneficial.
        </div>
        """, unsafe_allow_html=True)

    # Temperature
    if temp > 35:
        st.markdown("""
        <div class="rec-card rec-warning">
        🌡️ High temperature conditions detected. Adequate irrigation is recommended.
        </div>
        """, unsafe_allow_html=True)

    # Yield Category
    if prediction[0] > 5000:
        st.markdown("""
        <div class="rec-card rec-success">
        🌟 Excellent yield potential under current conditions.
        </div>
        """, unsafe_allow_html=True)

    elif prediction[0] > 3000:
        st.markdown("""
        <div class="rec-card rec-success">
        ✅ Good yield potential with scope for further improvement.
        </div>
        """, unsafe_allow_html=True)

    else:
        st.markdown("""
        <div class="rec-card rec-danger">
        ⚠️ Low yield potential detected. Improving soil nutrients and irrigation may help.
        </div>
        """, unsafe_allow_html=True)