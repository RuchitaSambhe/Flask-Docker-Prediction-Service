from flask import Flask, request, jsonify
import joblib
import numpy as np

# 1. Create Flask application
app = Flask(__name__)

# 2. Load the trained model
model = joblib.load("model.joblib")

# 3. Define flower names
class_names = [
    "Setosa",
    "Versicolor",
    "Virginica"
]


# 4. Home route
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Welcome to the ML Prediction Microservice",
        "status": "Running"
    })


# 5. Health check route
@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy"
    })


# 6. Prediction route
@app.route("/predict", methods=["POST"])
def predict():

    try:
        # Get input data
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({
                "error": "Request must contain valid JSON."
            }), 400

        if "features" not in data:
            return jsonify({
                "error": "Missing 'features' field."
            }), 400

        features = data["features"]

        # Validate input
        if not isinstance(features, list) or len(features) != 4:
            return jsonify({
                "error": "Provide exactly four numeric features."
            }), 400

        if any(
            isinstance(value, bool) or
            not isinstance(value, (int, float)) or
            not np.isfinite(value)
            for value in features
        ):
            return jsonify({
                "error": "All features must be finite numbers."
            }), 400

        # Convert input into NumPy array
        input_data = np.array(features, dtype=float).reshape(1, -1)

        # Make prediction
        prediction = int(model.predict(input_data)[0])

        # Calculate probabilities
        probabilities = model.predict_proba(input_data)[0]

        # Return prediction
        return jsonify({
            "prediction": class_names[prediction],
            "class_id": prediction,
            "probabilities": {
                class_names[i]: round(float(probabilities[i]), 4)
                for i in range(len(class_names))
            }
        })

    except Exception as error:
        return jsonify({
            "error": str(error)
        }), 500


# 7. Run Flask application
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
