
import os
import numpy as np
import mlflow
import mlflow.sklearn

from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)

# Connect to MLflow server
mlflow.set_tracking_uri("http://localhost:5001")
mlflow.set_experiment("Student-Internship-Prediction")

# Generate dataset
rng = np.random.default_rng(42)

technical = rng.integers(0, 101, 400)
coding = rng.integers(0, 101, 400)
projects = rng.integers(0, 6, 400)
communication = rng.integers(0, 101, 400)

X = np.column_stack([
    technical,
    coding,
    projects,
    communication
])

score = (
    0.30 * technical
    + 0.35 * coding
    + 0.20 * (projects / 5 * 100)
    + 0.15 * communication
)

y = (score >= 65).astype(int)

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Train and track model
with mlflow.start_run():

    model = make_pipeline(
        StandardScaler(),
        LogisticRegression(max_iter=1000)
    )

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)
    precision = precision_score(y_test, predictions, zero_division=0)
    recall = recall_score(y_test, predictions, zero_division=0)
    f1 = f1_score(y_test, predictions, zero_division=0)

    # Log parameters
    mlflow.log_param("model", "Logistic Regression")
    mlflow.log_param("dataset_size", 400)
    mlflow.log_param("test_size", 0.20)
    mlflow.log_param("max_iter", 1000)

    # Log metrics
    mlflow.log_metric("accuracy", accuracy)
    mlflow.log_metric("precision", precision)
    mlflow.log_metric("recall", recall)
    mlflow.log_metric("f1_score", f1)

    # Save trained model in MLflow
    mlflow.sklearn.log_model(
        sk_model=model,
        name="student-internship-model",
        input_example=X_test[:5]
    )

    print("Model training completed!")
    print("Accuracy:", accuracy)
    print("Precision:", precision)
    print("Recall:", recall)
    print("F1 Score:", f1)

print("MLflow tracking completed!")
