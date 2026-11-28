import pandas as pd
import joblib
import os

from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score
from sklearn.preprocessing import LabelEncoder

# 1. Load dataset
df = pd.read_csv(r"D:\fitness_recommendation_system\data\gym recommendation1.csv")

# 2. Drop unnecessary columns
columns_to_drop = [
    'ID',
    'Exercises',
    'Equipment',
    'Diet',
    'Recommendation'
]

for col in columns_to_drop:
    if col in df.columns:
        df.drop(col, axis=1, inplace=True)

# 3. Encode categorical columns
categorical_cols = [
    'Sex',
    'Hypertension',
    'Diabetes',
    'Level',
    'Fitness Goal',
    'Fitness Type'
]

label_encoders = {}

for col in categorical_cols:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    label_encoders[col] = le

# 4. Split features and target
X = df.drop('Fitness Type', axis=1)
y = df['Fitness Type']

# 5. Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 6. Train model
model = DecisionTreeClassifier(random_state=42)
model.fit(X_train, y_train)

# 7. Evaluate
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print(f"Model Accuracy: {accuracy * 100:.2f}%")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(BASE_DIR, "fitness_model.pkl")
ENCODER_PATH = os.path.join(BASE_DIR, "label_encoders.pkl")

# 8. Save model & encoders
joblib.dump(model, MODEL_PATH)
joblib.dump(label_encoders, ENCODER_PATH)

print("Model and encoders saved successfully!")

# encoders = joblib.load("ml_models/label_encoders.pkl")
# print(encoders['Level'].classes_)
