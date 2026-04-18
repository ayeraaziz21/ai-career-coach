# AI Career Coach
SE-412 Artificial Intelligence | CEP Project | NED University | Spring 2026

Amna Amir (SE-23012) | Syeda Ayera Aziz (SE-23017)

## What is this?
An AI-based career recommendation system using Random Forest ML model.
Predicts top 3 career matches from 25 careers based on skills and education.
Two input modes: Manual Form and PDF Resume Upload.

## Setup Instructions

### 1. Install dependencies
pip install -r requirements.txt

### 2. Generate the dataset
python data/generate_dataset.py

### 3. Train the model (takes about 1 minute)
python ml/train_model.py

### 4. Run the app
streamlit run app/main.py

### 5. Open in browser
http://localhost:8501

## Tech Stack
Python, Streamlit, scikit-learn, pdfminer.six, Plotly, pandas, numpy

## Model Accuracy
Random Forest: 84.88% on test set
25 career categories | 8,000 training samples