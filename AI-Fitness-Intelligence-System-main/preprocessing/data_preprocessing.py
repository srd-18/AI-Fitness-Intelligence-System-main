import pandas as pd

# 1. Load the dataset
df = pd.read_csv(r"D:\fitness_recommendation_system\data\gym recommendation1.csv")

# 2. Display first 5 rows
print("First 5 rows of the dataset:")
print(df.head())

print("\n" + "-"*50)

# 3. Dataset shape (rows, columns)
print("Dataset Shape:")
print(df.shape)

print("\n" + "-"*50)

# 4. Column names
print("Column Names:")
print(df.columns)

print("\n" + "-"*50)

# 5. Data types
print("Data Types:")
print(df.dtypes)

print("\n" + "-"*50)

# 6. Check missing values
print("Missing Values:")
print(df.isnull().sum())

print("\n" + "-"*50)

# 7. Basic statistical summary (numerical columns)
print("Statistical Summary:")
print(df.describe())

from sklearn.preprocessing import LabelEncoder

# 1. Drop unnecessary columns
if 'ID' in df.columns:
    df.drop('ID', axis=1, inplace=True)

# 2. Encode categorical columns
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

# 3. Separate features and target
X = df.drop('Fitness Type', axis=1)
y = df['Fitness Type']

print("Features shape:", X.shape)
print("Target shape:", y.shape)

