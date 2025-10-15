# train_model.py

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import joblib 
import warnings

# Ignore warnings that often appear for Logistic Regression on this dataset
warnings.filterwarnings("ignore")

print("--- Starting Model Training Workflow ---")

# 1. Load the Dataset
# Ensure 'diabetes.csv' is in the same directory as this script.
try:
    df = pd.read_csv('diabetes.csv') 
    print(" Data loaded successfully.")
except FileNotFoundError:
    print(" Error: 'diabetes.csv' not found. Please check the file name and location.")
    exit()

# 2. Basic Preprocessing (Replacing 0s with Mean)
# Columns like Glucose, BloodPressure, BMI, etc., cannot logically be zero for a patient.
# We replace these zero values with the mean of the respective column to impute missing data.
cols_to_replace = ['Glucose', 'BloodPressure', 'SkinThickness', 'Insulin', 'BMI']
for col in cols_to_replace:
    # Calculate the mean of non-zero values
    mean_value = df[df[col] != 0][col].mean()
    # Replace the 0s with the calculated mean
    df[col].replace(0, mean_value, inplace=True)
print(" Missing/Zero values imputed with column means.")


# 3. Separate Features (X) and Target (y)
X = df.drop('Outcome', axis=1) # Features (Inputs)
y = df['Outcome']              # Target (Output: 0=No Diabetes, 1=Diabetes)


# 4. Split Data (80% for training, 20% for testing)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
print(f"Dataset split: Training samples={len(X_train)}, Testing samples={len(X_test)}")


# 5. Train the Model (Using Logistic Regression, a simple and effective classifier)
# We use 'liblinear' solver for good performance on small datasets.
model = LogisticRegression(solver='liblinear', max_iter=200, random_state=42) 
model.fit(X_train, y_train)
print(" Logistic Regression Model trained.")


# 6. Evaluate Performance
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"Model Accuracy on Test Set: {accuracy * 100:.2f}%")


# 7. Save the Model
# Save the trained model object to a file for the Streamlit app to load later.
model_filename = 'diabetes_model.pkl'
joblib.dump(model, model_filename)
print(f"\n--- Model Training Complete ---")
print(f" Model saved successfully as '{model_filename}'.")
print("\nNEXT STEP: Run 'streamlit run streamlit_app.py'")