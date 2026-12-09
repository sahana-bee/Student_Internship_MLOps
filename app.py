
from flask import Flask, render_template, request, jsonify
import numpy as np
import os

from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# Initialize Flask
app = Flask(
    __name__,
    template_folder=os.path.dirname(os.path.abspath(__file__))
)

# STEP 1: Generate student dataset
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

# STEP 2: Generate training labels
score = (
    0.30 * technical
    + 0.35 * coding
    + 0.20 * (projects / 5 * 100)
    + 0.15 * communication
)

y = (score >= 65).astype(int)

# STEP 3: Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# STEP 4: Train ML model
model = make_pipeline(
    StandardScaler(),
    LogisticRegression(max_iter=1000)
)

model.fit(X_train, y_train)

print("Model training completed!")

# STEP 5: Evaluate model
predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("Model Accuracy:", round(accuracy * 100, 2), "%")


# STEP 6: Display dashboard
@app.route("/")
def home():

    return render_template(
        "dashboard.html",
        accuracy=round(accuracy * 100, 2),
        sample_count=len(X)
    )


# STEP 7: Student prediction
@app.route("/predict", methods=["POST"])
def predict():

    try:
        data = request.get_json()

        if not isinstance(data, dict):
            return jsonify({"error": "Invalid input"}), 400

        technical = float(data["technical"])
        coding = float(data["coding"])
        projects = int(data["projects"])
        communication = float(data["communication"])

        if not all(0 <= value <= 100 for value in
                   [technical, coding, communication]):
            return jsonify({"error": "Scores must be between 0 and 100"}), 400

        if not 0 <= projects <= 5:
            return jsonify({"error": "Projects must be between 0 and 5"}), 400

        student = np.array([[
            technical, coding, projects, communication
        ]])

        prediction = int(model.predict(student)[0])

        probabilities = model.predict_proba(student)[0]

        confidence = probabilities[prediction] * 100

        readiness = (
            "Internship Ready"
            if prediction == 1
            else "Needs Improvement"
        )

        recommendations = []

        if technical < 60:
            recommendations.append("Improve technical skills")

        if coding < 60:
            recommendations.append("Practice coding regularly")

        if projects < 2:
            recommendations.append("Build more practical projects")

        if communication < 60:
            recommendations.append("Improve communication skills")

        if not recommendations:
            recommendations.append(
                "Continue interview preparation"
            )

        return jsonify({
            "readiness": readiness,
            "confidence": round(float(confidence), 2),
            "recommendations": recommendations
        })

    except (ValueError, TypeError, KeyError):
        return jsonify({
            "error": "Please enter valid student details"
        }), 400


# STEP 8: Run Flask application
if __name__ == "__main__":

    app.run(debug=True)
