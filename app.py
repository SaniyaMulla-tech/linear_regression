
import pickle
import numpy as np
from flask import Flask, request, render_template_string

app = Flask(__name__)

# Load trained model
with open('linear_regression_model.pkl', 'rb') as file:
    model = pickle.load(file)

# Modern website design
HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>HomeValue | House Price Prediction</title>

    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Segoe UI', sans-serif;
            background: linear-gradient(135deg, #10172a, #202c50);
            color: white;
            min-height: 100vh;
        }

        nav {
            padding: 22px 8%;
            display: flex;
            justify-content: space-between;
            align-items: center;
            border-bottom: 1px solid #ffffff20;
        }

        .logo {
            font-size: 25px;
            font-weight: bold;
            color: #a78bfa;
        }

        nav span {
            color: #cbd5e1;
            font-size: 14px;
        }

        .container {
            max-width: 1100px;
            margin: 65px auto;
            padding: 20px;
        }

        .hero {
            text-align: center;
            margin-bottom: 40px;
        }

        .tag {
            display: inline-block;
            background: #312e81;
            color: #c4b5fd;
            padding: 8px 18px;
            border-radius: 25px;
            font-size: 13px;
            margin-bottom: 20px;
        }

        h1 {
            font-size: 42px;
            margin-bottom: 15px;
        }

        h1 span {
            color: #a78bfa;
        }

        .subtitle {
            color: #b8c3d9;
            line-height: 1.7;
        }

        .card {
            background: #ffffff;
            color: #1e293b;
            max-width: 850px;
            margin: auto;
            padding: 38px;
            border-radius: 20px;
            box-shadow: 0 20px 60px #00000040;
        }

        .card h2 {
            font-size: 23px;
            margin-bottom: 10px;
        }

        .card p {
            color: #64748b;
            margin-bottom: 28px;
        }

        .form-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 22px;
        }

        label {
            display: block;
            font-size: 14px;
            font-weight: 600;
            margin-bottom: 9px;
        }

        input {
            width: 100%;
            padding: 14px;
            border: 1px solid #dbe1eb;
            border-radius: 9px;
            font-size: 15px;
            outline: none;
            transition: 0.3s;
        }

        input:focus {
            border-color: #8b5cf6;
            box-shadow: 0 0 0 3px #8b5cf630;
        }

        button {
            width: 100%;
            margin-top: 30px;
            padding: 16px;
            border: none;
            border-radius: 10px;
            background: linear-gradient(90deg, #6d5dfc, #9333ea);
            color: white;
            font-size: 17px;
            font-weight: bold;
            cursor: pointer;
            transition: 0.3s;
        }

        button:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 20px #6d5dfc50;
        }

        .result {
            text-align: center;
            margin-top: 25px;
            padding: 30px;
            background: #f3f0ff;
            border-radius: 15px;
        }

        .result h3 {
            color: #64748b;
            font-size: 17px;
            margin-bottom: 12px;
        }

        .price {
            font-size: 36px;
            color: #6d28d9;
            font-weight: bold;
        }

        .back {
            display: inline-block;
            margin-top: 20px;
            color: #6d28d9;
            text-decoration: none;
            font-weight: bold;
        }

        footer {
            text-align: center;
            padding: 25px;
            color: #94a3b8;
            font-size: 13px;
        }

        @media(max-width: 600px) {
            h1 {
                font-size: 30px;
            }

            .form-grid {
                grid-template-columns: 1fr;
            }

            .card {
                padding: 24px;
            }

            .container {
                margin-top: 35px;
            }
        }
    </style>
</head>

<body>

    <nav>
        <div class="logo">⌂ HomeValue</div>
        <span>AI Powered Real Estate</span>
    </nav>

    <div class="container">

        <div class="hero">
            <div class="tag">MACHINE LEARNING PROJECT</div>

            <h1>Find Your Home's <span>True Value</span></h1>

            <p class="subtitle">
                Smart house price prediction using Linear Regression.
                Enter your property details to estimate its value.
            </p>
        </div>

        <div class="card">

            <h2>Property Details</h2>

            <p>Enter the information about your house below.</p>

            <form action="/predict" method="POST">

                <div class="form-grid">

                    <div>
                        <label>Square Footage</label>
                        <input type="number" step="any"
                        name="square" placeholder="e.g. 2000" required>
                    </div>

                    <div>
                        <label>Bedrooms</label>
                        <input type="number" step="any"
                        name="bedrooms" placeholder="e.g. 3" required>
                    </div>

                    <div>
                        <label>Bathrooms</label>
                        <input type="number" step="any"
                        name="bathrooms" placeholder="e.g. 2" required>
                    </div>

                    <div>
                        <label>Year Built</label>
                        <input type="number" step="1"
                        name="year" placeholder="e.g. 2015" required>
                    </div>

                    <div>
                        <label>Lot Size</label>
                        <input type="number" step="any"
                        name="lot" placeholder="Enter lot size" required>
                    </div>

                    <div>
                        <label>Garage Size</label>
                        <input type="number" step="any"
                        name="garage" placeholder="Enter garage size" required>
                    </div>

                    <div>
                        <label>Neighborhood Quality</label>
                        <input type="number" step="any"
                        name="quality" placeholder="Enter quality score" required>
                    </div>

                </div>

                <button type="submit">
                    Predict House Price →
                </button>

            </form>

            {% if prediction is not none %}
            <div class="result">
                <h3>Estimated Property Value</h3>
                <div class="price">{{ prediction }}</div>
                <a href="/" class="back">← Predict Another Property</a>
            </div>
            {% endif %}

        </div>
    </div>

    <footer>
        © 2026 HomeValue | Built with Python & Machine Learning
    </footer>

</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML, prediction=None)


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

    return render_template_string(
        HTML,
        prediction=f"{prediction:,.2f}"
    )


if __name__ == '__main__':
    app.run(debug=True)
