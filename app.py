import streamlit as st
import pickle
import numpy as np
import pandas as pd

st.set_page_config(page_title="Laptop Price Predictor", page_icon="💻")

# ---------------- Background & Styling ----------------
st.markdown("""
<style>
[data-testid="stAppViewContainer"] {
    background: #008080;
}

/* Labels white */
label {
    color: white !important;
    font-weight: bold !important;
}

/* Title white */
h1 {
    color: white !important;
    text-align: center;
}

/* Selectbox main text black */
div[data-baseweb="select"] span {
    color: black !important;
}

/* Dropdown options black */
ul[role="listbox"] li {
    color: black !important;
}

/* Number input text black */
input {
    color: black !important;
}

/* Button style */
.stButton>button {
    background-color: #4b0082;
    color: black;
    border-radius: 10px;
    height: 45px;
    width: 100%;
    font-size: 16px;
    border: none;
}

.stButton>button:hover {
    background-color: #0072ff;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# ---------------- Load Model ----------------
model = pickle.load(open("model.pkl", "rb"))
columns = pickle.load(open("columns.pkl", "rb"))

# ---------------- Title ----------------
st.title("💻 Laptop Price Predictor")

# ---------------- Inputs ----------------
company = st.selectbox("Brand", ["Apple","HP","Dell","Lenovo","Asus","Acer"])
type_name = st.selectbox("Type", ["Ultrabook","Notebook","Gaming"])
ram = st.selectbox("RAM (GB)", [4,8,16,32])
weight = st.number_input("Weight (kg)")
ppi = st.number_input("PPI")
touch = st.selectbox("Touchscreen", [0,1])
ips = st.selectbox("IPS", [0,1])
cpu = st.selectbox("CPU", ["i3","i5","i7","Other"])
gpu = st.selectbox("GPU Brand", ["Intel","AMD","Nvidia"])
ssd = st.number_input("SSD (GB)")
hdd = st.number_input("HDD (GB)")

# ---------------- Prediction ----------------
if st.button("Predict Price"):

    input_dict = {
        'Ram': ram,
        'Weight': weight,
        'Touchscreen': touch,
        'Ips': ips,
        'ppi': ppi,
        'SSD': ssd,
        'HDD': hdd
    }

    input_df = pd.DataFrame([input_dict])
    input_df = input_df.reindex(columns=columns, fill_value=0)

    prediction = model.predict(input_df)[0]
    final_price = np.exp(prediction)

    st.markdown(
        f"<h2 style='color:white; text-align:center;'>Estimated Price: ₹ {int(final_price)}</h2>",
        unsafe_allow_html=True
    )
