# 🎓 Student Lifestyle & Academic Performance Predictor

A Machine Learning web application that predicts students' final marks (out of 100) based on their academic performance and lifestyle habits.

## 🚀 Live Application

**Try the application here:**

[Student Lifestyle & Academic Performance Predictor](https://student-marks-predictor-ml-project.streamlit.app/)

## 📌 Project Overview

This project uses **Linear Regression** to predict a student's final academic marks using factors such as study hours, sleep, screen time, attendance, physical activity, stress level and previous marks.

The application allows users to enter student details and receive a predicted final score through an interactive Streamlit interface.

## ✨ Features

- Predicts final marks out of 100.
- Takes academic and lifestyle inputs.
- Considers study habits, sleep and attendance.
- Includes stress-level information.
- Displays predictions through a Streamlit web application.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Streamlit
- Joblib

## 📊 Dataset Information

The project uses a synthetic dataset containing **1,000 student records and 11 columns**.

Important features include:

- Study Hours
- Screen Time
- Sleep Hours
- Physical Activity
- Attendance
- Stress Level
- Social Media Hours
- Study Breaks
- Previous Marks

**Target Variable:** `Final_Marks`

## ⚙️ Machine Learning Workflow

1. Dataset creation and exploration
2. Data preprocessing
3. Categorical encoding using Label Encoding
4. Feature scaling using MinMaxScaler
5. Train-test split
6. Linear Regression model training
7. Model evaluation
8. Streamlit application development
9. Deployment using Streamlit Community Cloud

## 📈 Model Performance

The Linear Regression model achieved the following results:

| Evaluation Metric | Score |
|---|---:|
| MAE | 4.46 |
| MSE | 33.76 |
| RMSE | 5.81 |
| R² Score | 64.50% |

## 💻 Run Locally

Clone the repository:

```bash
git clone https://github.com/Rajshekhar9084/Student_Marks_Predictor.ML_project.git
```

Navigate to the project directory:

```bash
cd Student_Marks_Predictor.ML_project
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the Streamlit application:

```bash
streamlit run app.py
```

## 📁 Project Files

- `app.py` – Streamlit application
- `linear_model.pkl` – Trained Linear Regression model
- `scaler.pkl` – Saved MinMaxScaler
- `columns.pkl` – Saved feature column names
- `requirements.txt` – Project dependencies

## ⚠️ Disclaimer

This project uses a synthetic dataset and is developed for educational and demonstration purposes. Predictions are estimates and should not be treated as actual academic assessments.

## 👨‍💻 Author

**Rajshekhar**

[GitHub Repository](https://github.com/Rajshekhar9084/Student_Marks_Predictor.ML_project) | [Live Application](https://student-marks-predictor-ml-project.streamlit.app/)
