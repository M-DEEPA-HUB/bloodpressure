import streamlit as st
import numpy as np
from sklearn.linear_model import LogisticRegression

st.title("🩺 BP Classification ")

# -------------------------
# STEP 1: Create sample dataset
# -------------------------
# BP values (systolic)
X = np.array([
    [80], [85], [88],   # Low
    [95], [100], [110], [120],   # Normal
    [130], [140], [150], [160]   # High
])

# Labels: 0 = Low, 1 = Normal, 2 = High
y = np.array([
    0, 0, 0,
    1, 1, 1, 1,
    2, 2, 2, 2
])

# -------------------------
# STEP 2: Train model
# -------------------------
model = LogisticRegression()
model.fit(X, y)

# -------------------------
# STEP 3: User input
# -------------------------
bp = st.number_input("Enter BP Value", value=120)

# -------------------------
# STEP 4: Prediction
# -------------------------
if st.button("Check BP"):

    prediction = model.predict([[bp]])

    if prediction[0] == 0:
        st.error("Low Blood Pressure ⚠️")

    elif prediction[0] == 1:
        st.success("Normal Blood Pressure ✅")

    else:
        st.warning("High Blood Pressure 🚨")