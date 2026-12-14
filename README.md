# Flask Docker Prediction Service

## Project Overview

This project demonstrates a machine learning prediction microservice developed using Python and Flask and containerized using Docker.

The application uses a trained Logistic Regression model to classify Iris flowers into three categories: Setosa, Versicolor, and Virginica.

It provides REST API endpoints that accept input features and return predictions in JSON format.

## Objectives

- Train a machine learning model using Scikit-learn.
- Save and load the trained model using Joblib.
- Create REST API endpoints using Flask.
- Accept user input through HTTP POST requests.
- Return predictions in JSON format.
- Containerize the application using Docker.
- Run and test the microservice locally.

## Technologies Used

- Python
- Flask
- Scikit-learn
- NumPy
- Joblib
- Docker

## Project Structure

```text
Flask-Docker-Prediction-Service/
├── app.py
├── train_model.py
├── model.joblib
├── requirements.txt
├── Dockerfile
├── .dockerignore
└── README.md
```

## Model Information

- Dataset: Iris Dataset
- Algorithm: Logistic Regression
- Input Features: 4
- Output Classes: 3
  - Setosa
  - Versicolor
  - Virginica

## API Endpoints

| Endpoint | Method | Description |
|---|---|---|
| / | GET | Welcome message |
| /health | GET | Health check |
| /predict | POST | Predict flower category |

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Train the Model

```bash
python train_model.py
```

This generates the trained model file `model.joblib`.

## Run Locally

```bash
python app.py
```

The application runs on:

```text
http://localhost:5000
```

## Prediction Request

Send a POST request to `/predict` with the following JSON:

```json
{
    "features": [5.1, 3.5, 1.4, 0.2]
}
```

## Build Docker Image

```bash
docker build -t iris-prediction-service .
```

## Run Docker Container

```bash
docker run -d -p 5000:5000 --name iris-container iris-prediction-service
```

## Test the Application

Health check:

```text
http://localhost:5000/health
```

Prediction endpoint:

```text
http://localhost:5000/predict
```

The prediction endpoint accepts POST requests with four numeric flower features.

## Conclusion

This project demonstrates how to deploy a trained machine learning model as a Flask-based REST API and package it using Docker.

It provides a simple example of a locally deployable machine learning microservice.
