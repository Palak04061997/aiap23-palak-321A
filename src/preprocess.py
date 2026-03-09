'''
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import pandas as pd

def preprocess(df):

    # Convert categorical variables
    df = pd.get_dummies(df, drop_first=True)

    # Fill missing values
    df = df.fillna(df.median())

    X = df.drop("PurchaseCompleted", axis=1)
    y = df["PurchaseCompleted"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    scaler = StandardScaler()

    X_train = scaler.fit_transform(X_train)
    X_test = scaler.transform(X_test)

    return X_train, X_test, y_train, y_test
    '''
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
import pandas as pd

def preprocess_data(df):

    target_col = "PurchaseCompleted"

    X = df.drop(target_col, axis=1)
    y = df[target_col]

    # Fill missing values
    X = X.fillna(0)

    # Convert categorical variables
    X = pd.get_dummies(X)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    feature_names = X_train.columns   # save column names

    scaler = StandardScaler()

    X_train = scaler.fit_transform(X_train)
    X_test = scaler.transform(X_test)

    return X_train, X_test, y_train, y_test, feature_names