
import pandas as pd
from sklearn.linear_model import Lasso
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
import pickle
import os

# Load data
data = pd.read_csv("dataset/skincare.csv")

# Encode categorical features
le_skin = LabelEncoder()
le_ing = LabelEncoder()
le_sens = LabelEncoder()

data["SkinType"] = le_skin.fit_transform(data["SkinType"])
data["Ingredients"] = le_ing.fit_transform(data["Ingredients"])
data["Sensitivity"] = le_sens.fit_transform(data["Sensitivity"])

X = data[["SkinType", "Ingredients", "Humidity", "UsageFrequency", "Sensitivity", "Age"]]
y = data["Effectiveness"]

# Train model
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = Lasso(alpha=0.1)
model.fit(X_train, y_train)

# Save model
os.makedirs("model", exist_ok=True)
pickle.dump(model, open("model/lasso_model.pkl", "wb"))

# Save encoders
pickle.dump(le_skin, open("model/skin_encoder.pkl", "wb"))
pickle.dump(le_ing, open("model/ing_encoder.pkl", "wb"))
pickle.dump(le_sens, open("model/sens_encoder.pkl", "wb"))

print("Model trained and saved.")
