from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
import pandas as pd

#def train_models(X_train, y_train):
def train_models(X_train, y_train, feature_names):
    models = {}

    models["logistic"] = LogisticRegression(max_iter=2000)
    models["logistic"].fit(X_train, y_train)

    models["random_forest"] = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)
    models["random_forest"].fit(X_train, y_train)

    models["svm"] = SVC()
    models["svm"].fit(X_train, y_train)

    # Feature importance from Random Forest
    importances = models["random_forest"].feature_importances_
    #features = X_train.columns
    features = feature_names
    importance_df = pd.DataFrame({
        "feature": features,
        "importance": importances
    }).sort_values(by="importance", ascending=False)

    print("\nTop Important Features:")
    print(importance_df.head(10))

    return models