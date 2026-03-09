# Online Shopping Purchase Prediction

# Project Overview

This project builds an end-to-end machine learning pipeline to predict whether a visitor to an e-commerce website will complete a purchase during their browsing session.

The dataset is stored in a SQLite database and contains information about customer browsing behavior such as page value, bounce rate, exit rate, and traffic source.

The pipeline loads the data, performs preprocessing and feature engineering, trains multiple machine learning models, and evaluates their performance.

The objective is to identify patterns in user behaviour and determine which factors influence purchase completion.

---

# Repository Structure

```
aiap23-project
│
├── data
│   └── online_shopping.db
│
├── src
│   ├── data_loader.py
│   ├── preprocess.py
│   ├── train.py
│   ├── evaluate.py
│   └── main.py
│
├── eda.ipynb
├── requirements.txt
├── run.sh
└── README.md
```

Description of key components:

* **data/** contains the SQLite database used for the project.
* **src/** contains the Python scripts implementing the machine learning pipeline.
* **eda.ipynb** contains exploratory data analysis of the dataset.
* **run.sh** executes the full machine learning pipeline.
* **requirements.txt** lists the Python dependencies.

---

# Pipeline Overview

The machine learning pipeline consists of the following steps:

1. **Data Loading**

The dataset is stored in a SQLite database.
`data_loader.py` connects to the database and retrieves the dataset using SQL queries.

2. **Data Preprocessing**

The preprocessing step prepares the data for model training. This includes:

* Handling missing values
* Converting categorical variables into numerical format using one-hot encoding
* Splitting the dataset into training and testing sets
* Scaling numerical features to ensure models such as SVM perform properly

3. **Model Training**

Three different machine learning models are trained:

* Logistic Regression
* Random Forest
* Support Vector Machine (SVM)

Training multiple models allows comparison of performance across different algorithms.

4. **Feature Importance Analysis**

Random Forest is used to calculate feature importance scores to understand which variables most influence purchase decisions.

5. **Model Evaluation**

The trained models are evaluated on the test dataset using classification metrics.

---

# Feature Processing

The following table summarises how each feature is processed in the pipeline.

| Feature             | Type        | Processing       |
| ------------------- | ----------- | ---------------- |
| CustomerType        | Categorical | One-hot encoding |
| TrafficSource       | Categorical | One-hot encoding |
| GeographicRegion    | Categorical | One-hot encoding |
| ProductPageTime     | Numerical   | Standard scaling |
| BounceRate          | Numerical   | Standard scaling |
| ExitRate            | Numerical   | Standard scaling |
| PageValue           | Numerical   | Standard scaling |
| SpecialDayProximity | Numerical   | Standard scaling |

The target variable **PurchaseCompleted** is used as the prediction label.

---

# EDA Summary

Exploratory Data Analysis was conducted in `eda.ipynb` to better understand the dataset.

Key observations include:

* Most browsing sessions do not result in a purchase.
* Sessions with higher **PageValue** tend to be associated with purchases.
* Higher **BounceRate** and **ExitRate** are generally linked to sessions where users leave without buying.
* Returning visitors appear more likely to complete purchases compared to new visitors.

These findings informed the choice of models and preprocessing steps used in the pipeline.

---

# Model Choice

Three machine learning models were selected for this project.

### Logistic Regression

Logistic regression is a simple and interpretable baseline model for binary classification problems.

### Random Forest

Random forest is an ensemble model that performs well on tabular datasets and can capture nonlinear relationships between features.

### Support Vector Machine (SVM)

SVM can perform well in high-dimensional feature spaces and benefits from feature scaling during preprocessing.

Using multiple models allows comparison and helps determine which model performs best on the dataset.

---

# Model Evaluation

Models are evaluated using the following metrics:

**Accuracy**
Measures the proportion of correct predictions.

**Precision**
Measures how many predicted positive cases are actually positive.

**Recall**
Measures how many actual positive cases are correctly predicted.

**F1 Score**
A balance between precision and recall, especially useful when dealing with class imbalance.

These metrics provide a more complete view of model performance than accuracy alone.

---

# Key Results

Feature importance analysis suggests that the following features are most influential in predicting purchases:

* PageValue
* ProductPageTime
* ExitRate
* BounceRate

These variables reflect user engagement with the website and browsing behaviour.

---

# Running the Pipeline

Install the dependencies:

```
pip install -r requirements.txt
```

Run the machine learning pipeline:

```
bash run.sh
```

The script executes the full pipeline including:

* Data loading
* Preprocessing
* Model training
* Model evaluation

---

# Deployment Considerations

If this model were deployed in a real system, it could be integrated into a web analytics platform to predict purchase intent in real time.

Possible improvements could include:

* continuous retraining with new data
* monitoring model performance over time
* integration with marketing or recommendation systems
* using more advanced models such as gradient boosting

---

# Requirements

Python version: 3.8+

Required libraries:

* pandas
* numpy
* scikit-learn
* matplotlib
* seaborn
