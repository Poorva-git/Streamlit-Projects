import streamlit as st

# Page configuration
st.set_page_config(
    page_title="BMI Calculator",
    page_icon="🏋️",
    layout="centered"
)

# Title
st.title("🏋️ BMI Calculator")

st.write("Calculate your Body Mass Index (BMI) and understand your health category.")

# Sidebar
st.sidebar.title("About BMI")
st.sidebar.write(
    """
    BMI (Body Mass Index) is a measure that uses your
    height and weight to estimate body fat.

    Categories:
    - Below 18.5: Underweight
    - 18.5 - 24.9: Normal Weight
    - 25 - 29.9: Overweight
    - 30+: Obese
    """
)

# Inputs
col1, col2 = st.columns(2)

with col1:
    weight = st.number_input(
        "Weight (kg)",
        min_value=1.0,
        max_value=300.0,
        value=50.0
    )

with col2:
    height = st.number_input(
        "Height (cm)",
        min_value=50.0,
        max_value=250.0,
        value=160.0
    )

# Button
if st.button("Calculate BMI"):

    height_m = height / 100

    bmi = weight / (height_m ** 2)

    st.subheader("Your Result")

    st.success(f"Your BMI is: {bmi:.2f}")

    if bmi < 18.5:
        st.warning("Category: Underweight")

    elif bmi < 25:
        st.success("Category: Normal Weight")

    elif bmi < 30:
        st.warning("Category: Overweight")

    else:
        st.error("Category: Obese")
        
        
        
