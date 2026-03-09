from data_loader import load_data
from preprocess import preprocess_data
from train import train_models
from evaluate import evaluate

df = load_data()

#X_train, X_test, y_train, y_test = preprocess(df)

X_train, X_test, y_train, y_test, feature_names = preprocess_data(df)
#models = train_models(X_train, y_train)
models = train_models(X_train, y_train, feature_names)
evaluate(models, X_test, y_test)