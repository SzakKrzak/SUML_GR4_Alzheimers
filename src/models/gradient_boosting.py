from sklearn.ensemble import HistGradientBoostingClassifier

def train_gradient_boosting(X_train, y_train):
    model = HistGradientBoostingClassifier(learning_rate=0.05, random_state=42)
    model.fit(X_train, y_train)
    return model