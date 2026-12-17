
import pickle
import numpy as np
from flask import Flask, request, render_template_string

app = Flask(__name__)

# Load trained model
with open('linear_regression_model.pkl', 'rb') as file:
    model = pickle.load(file)

@app.route('/')
def home():
    return render_template_string("""
    <h1>House Price Prediction</h1>

    <form action="/predict" method="post">
        <input name="square" placeholder="Square Footage" required>
        <input name="bedrooms" placeholder="Bedrooms" required>
        <input name="bathrooms" placeholder="Bathrooms" required>
        <input name="year" placeholder="Year Built" required>
        <input name="lot" placeholder="Lot Size" required>
        <input name="garage" placeholder="Garage Size" required>
        <input name="quality" placeholder="Neighborhood Quality" required>
        <button type="submit">Predict Price</button>
    </form>
    """)

@app.route('/predict', methods=['POST'])
def predict():
    features = [
        float(request.form['square']),
        float(request.form['bedrooms']),
        float(request.form['bathrooms']),
        float(request.form['year']),
        float(request.form['lot']),
        float(request.form['garage']),
        float(request.form['quality'])
    ]

    prediction = model.predict([features])[0]

    return f"<h1>Predicted House Price: {prediction:,.2f}</h1><a href='/'>Go Back</a>"

if __name__ == '__main__':
    app.run(debug=True)
