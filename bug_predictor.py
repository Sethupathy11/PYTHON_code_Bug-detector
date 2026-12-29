
import os
import joblib
import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score


BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_PATH = os.path.join(
    BASE_DIR, "dataset", "bug_data.csv"
)

MODEL_DIR = os.path.join(BASE_DIR, "models")

MODEL_PATH = os.path.join(
    MODEL_DIR, "bug_model.pkl"
)

FEATURES = [
    "loc",
    "complexity",
    "loops",
    "conditions",
    "functions",
    "exception_handling"
]


def train_model():
    os.makedirs(MODEL_DIR, exist_ok=True)

    data = pd.read_csv(DATA_PATH)

    X = data[FEATURES]
    y = data["bug"]

    if y.nunique() < 2:
        raise ValueError("Dataset must contain both labels 0 and 1.")

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.25,
        random_state=42,
        stratify=y
    )

    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        class_weight="balanced"
    )

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    joblib.dump(model, MODEL_PATH)

    return accuracy


def extract_features(code):
    import ast

    try:
        tree = ast.parse(code)
    except SyntaxError:
        return {
            "loc": len(code.splitlines()),
            "complexity": 0,
            "loops": 0,
            "conditions": 0,
            "functions": 0,
            "exception_handling": 0
        }

    loops = sum(
        isinstance(node, (ast.For, ast.While))
        for node in ast.walk(tree)
    )

    conditions = sum(
        isinstance(node, (ast.If, ast.IfExp))
        for node in ast.walk(tree)
    )

    functions = sum(
        isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
        for node in ast.walk(tree)
    )

    exception_handling = sum(
        isinstance(node, ast.ExceptHandler)
        for node in ast.walk(tree)
    )

    complexity = loops + conditions + 1

    return {
        "loc": len(code.splitlines()),
        "complexity": complexity,
        "loops": loops,
        "conditions": conditions,
        "functions": functions,
        "exception_handling": exception_handling
    }


def predict_bug(code):
    if not os.path.exists(MODEL_PATH):
        train_model()

    model = joblib.load(MODEL_PATH)

    features = extract_features(code)

    input_data = pd.DataFrame(
        [features],
        columns=FEATURES
    )

    probability = model.predict_proba(input_data)[0]

    classes = list(model.classes_)

    if 1 in classes:
        risk = probability[classes.index(1)] * 100
    else:
        risk = 0

    return {
        "risk_score": round(float(risk), 2),
        "prediction": (
            "High Risk" if risk >= 70
            else "Medium Risk" if risk >= 40
            else "Low Risk"
        ),
        "features": features
    }


if __name__ == "__main__":
    accuracy = train_model()
    print("Model training completed!")
    print("Demo dataset accuracy:", round(accuracy * 100, 2), "%")
    print("Model saved at:", MODEL_PATH)
