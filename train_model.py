import joblib

from sklearn.datasets import load_iris
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression


# 1. Load the Iris dataset
iris = load_iris()

X = iris.data
y = iris.target

# 2. Create a machine learning pipeline
model = Pipeline([
    ("scaler", StandardScaler()),
    ("classifier", LogisticRegression(max_iter=200))
])

# 3. Train the model
model.fit(X, y)

# 4. Save the trained model
joblib.dump(model, "model.joblib")

print("Model trained successfully!")
print("Model saved as model.joblib")
