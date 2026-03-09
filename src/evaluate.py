from sklearn.metrics import accuracy_score, classification_report

def evaluate(models, X_test, y_test):

    for name, model in models.items():

        pred = model.predict(X_test)

        print(name)
        print("Accuracy:", accuracy_score(y_test, pred))
        print(classification_report(y_test, pred))