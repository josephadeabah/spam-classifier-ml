# Spam Email Classifier – Machine Learning Project

## Project Overview

This project is a Machine Learning classification system that classifies text messages as **Spam** or **Not Spam (Ham)** using Natural Language Processing (NLP) and a supervised machine learning algorithm.

The goal of this project is to demonstrate an end-to-end machine learning workflow including:

* Text data processing
* Feature extraction
* Model training
* Model evaluation
* Model persistence
* Prediction / Inference

---

## Machine Learning Technique Used

This project uses **Supervised Machine Learning** with a **Binary Classification** algorithm.

### Algorithm Used

* Naive Bayes (Multinomial Naive Bayes)

### NLP Technique Used

* Bag of Words
* CountVectorizer (Text → Numerical Features)

### Problem Type

* Text Classification
* Binary Classification
* Natural Language Processing (NLP)

---

## Project Workflow

1. Load text dataset
2. Convert text data into numerical features using CountVectorizer
3. Split dataset into training and testing sets
4. Train Naive Bayes classification model
5. Evaluate model accuracy
6. Save trained model and vectorizer
7. Load saved model
8. Predict new messages

---

## Project Structure

```
spam-classifier-ml/
│
├── dataset.csv
├── train.py
├── predict.py
├── model.pkl
├── vectorizer.pkl
├── requirements.txt
└── README.md
```

---

## How to Run the Project

### 1. Install Dependencies

```
pip install -r requirements.txt
```

### 2. Train the Model

```
python train.py
```

### 3. Run Predictions

```
python predict.py
```

---

## Example Predictions

| Message                 | Prediction |
| ----------------------- | ---------- |
| Win money now           | Spam       |
| Let's meet tomorrow     | Ham        |
| Claim your free prize   | Spam       |
| Are you coming to class | Ham        |

---

## Technologies Used

* Python
* NumPy
* Pandas
* Scikit-learn
* Joblib

---

## Machine Learning Concepts Demonstrated

* Supervised Learning
* Text Vectorization
* Feature Extraction
* Train/Test Split
* Model Training
* Model Evaluation (Accuracy)
* Model Persistence
* Prediction / Inference
* Natural Language Processing (NLP)

---

## Author

Joseph Adeabah
AI/ML & Python Backend Developer – Portfolio Project
