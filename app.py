
from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

model = pickle.load(open("model/lasso_model.pkl", "rb"))
le_skin = pickle.load(open("model/skin_encoder.pkl", "rb"))
le_ing = pickle.load(open("model/ing_encoder.pkl", "rb"))
le_sens = pickle.load(open("model/sens_encoder.pkl", "rb"))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    skin = le_skin.transform([request.form['skin']])[0]
    ing = le_ing.transform([request.form['ingredient']])[0]
    humidity = float(request.form['humidity'])
    freq = int(request.form['frequency'])
    sens = le_sens.transform([request.form['sensitivity']])[0]
    age = int(request.form['age'])

    features = np.array([[skin, ing, humidity, freq, sens, age]])
    prediction = model.predict(features)[0]

    return render_template('result.html', score=round(prediction, 2))

if __name__ == '__main__':
    app.run(debug=True)
