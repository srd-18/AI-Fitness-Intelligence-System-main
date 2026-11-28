import joblib
import pandas as pd
import os
import sys
from recommendation.recommendation_engine import recommend_plan
from llm.llm_generator import generate_fitness_advice

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

# --------------------------------------------------
# Load model and encoders
# --------------------------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(BASE_DIR, "fitness_model.pkl")
ENCODER_PATH = os.path.join(BASE_DIR, "label_encoders.pkl")

model = joblib.load(MODEL_PATH)
label_encoders = joblib.load(ENCODER_PATH)


# --------------------------------------------------
# Normalize categorical input using encoder classes
# --------------------------------------------------
def normalize_input(user_input, label_encoders):

    for col, encoder in label_encoders.items():
        if col == "Fitness Type":
            continue

        if col in user_input:
            value = str(user_input[col]).strip().lower()

            for cls in encoder.classes_:
                if value == str(cls).strip().lower():
                    user_input[col] = cls
                    break

    return user_input


# --------------------------------------------------
# Predict fitness type
# --------------------------------------------------
def predict_fitness_type(user_input: dict):

    # Normalize categorical inputs
    user_input = normalize_input(user_input, label_encoders)

    df = pd.DataFrame([user_input])

    # Encode categorical columns only
    for col, encoder in label_encoders.items():
        if col in df.columns and col != "Fitness Type":
            df[col] = encoder.transform(df[col])

    prediction = model.predict(df)[0]

    # Decode prediction
    fitness_type = label_encoders["Fitness Type"].inverse_transform([prediction])[0]

    return fitness_type


# --------------------------------------------------
# Test
# --------------------------------------------------
if __name__ == "__main__":

    sample_user = {
        'Sex': 'Male',
        'Age': 28,
        'Height': 172,
        'Weight': 75,
        'Hypertension': 'No',
        'Diabetes': 'No',
        'BMI': 25.4,
        'Level': 'Overweight',
        'Fitness Goal': 'Weight Loss'
    }

    fitness_type = predict_fitness_type(sample_user)
    print("Predicted Fitness Type:", fitness_type)

    plan = recommend_plan(
        fitness_type,
        sample_user["Fitness Goal"],
        sample_user["Level"],
        sample_user["Diabetes"],
        sample_user["Hypertension"]
    )
    print("Fitness Type:", fitness_type)
    print("Workout Plan:", plan["Workout Plan"])
    print("Diet Plan:", plan["Diet Plan"])
    print("Safety Notes:", plan["Safety Notes"])


    advice = generate_fitness_advice(
        fitness_type,
        plan["Workout Plan"],
        plan["Diet Plan"],
        plan["Safety Notes"]
    )

    print("\n AI Generated Fitness Advice: \n")
    print(advice)