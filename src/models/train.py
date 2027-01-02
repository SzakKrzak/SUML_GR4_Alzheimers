from src.data.data_exploration import prepare_data
from sklearn.model_selection import train_test_split
from src.models.decision_tree import train_decision_tree
from src.models.gradient_boosting import train_gradient_boosting
from src.models.logistic_regression import train_logistic_regression
from src.models.random_forest import train_random_forest
from sklearn.metrics import accuracy_score, recall_score, f1_score
import json




X, y = prepare_data()
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)

res = {}

models = {
    "Logistic Regression": train_logistic_regression(X_train, y_train),
    "Decision Tree": train_decision_tree(X_train, y_train),
    "Random Forest": train_random_forest(X_train, y_train),
    "Gradient Boosting": train_gradient_boosting(X_train, y_train)
}

for name, model in models.items():
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    recall = recall_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred)

    res[name] = {
        "accuracy": accuracy,
        "recall": recall,
        "f1": f1
    }

with open("outputs/results.json", "w") as file:
    json.dump(res, file, indent=4)