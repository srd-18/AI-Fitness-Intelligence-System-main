import streamlit as st
from pipeline.fitness_pipeline import fitness_recommendation_pipeline

st.set_page_config(page_title="AI Fitness Recommendation System", layout="centered")

st.title("🏋️ AI-Powered Fitness Recommendation System")

st.write("Enter your details to get a personalized fitness and diet plan.")

# -------- USER INPUT -------- #

sex = st.selectbox("Sex", ["Male", "Female"])
age = st.number_input("Age", min_value=10, max_value=80, value=25)
height = st.number_input("Height (cm)", min_value=100, max_value=220, value=170)
weight = st.number_input("Weight (kg)", min_value=30, max_value=200, value=70)

hypertension = st.selectbox("Hypertension", ["No", "Yes"])
diabetes = st.selectbox("Diabetes", ["No", "Yes"])

level = st.selectbox("BMI Level", ["Underweight", "Normal", "Overweight", "Obese"])
goal = st.selectbox("Fitness Goal", ["Weight Loss", "Muscle Gain", "Maintain Fitness"])

# -------- BUTTON -------- #

if st.button("Generate Recommendation"):

    user_data = {
        'Sex': sex,
        'Age': age,
        'Height': height,
        'Weight': weight,
        'Hypertension': hypertension,
        'Diabetes': diabetes,
        'BMI': weight / ((height/100)**2),
        'Level': level,
        'Fitness Goal': goal
    }

    result = fitness_recommendation_pipeline(user_data)

    st.subheader("📊 Predicted Fitness Type")
    st.success(result["fitness_type"])

    st.subheader("🏋️ Workout Plan")
    st.write(result["workout_plan"])

    st.subheader("🥗 Diet Plan")
    st.write(result["diet_plan"])

    st.subheader("⚠️ Safety Notes")
    st.write(result["safety_notes"])

    st.subheader("🤖 Final Recommendation")
    st.info(result["llm_response"])

    st.write(result)