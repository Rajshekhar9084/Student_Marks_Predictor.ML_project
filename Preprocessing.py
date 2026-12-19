import pandas as pd
from sklearn.preprocessing import LabelEncoder,MinMaxScaler
from sklearn.model_selection import train_test_split
import joblib 
df = pd.read_csv("student_lifestyle_performance_dataset.csv")

print(df.head())
print(df.columns)

print(df.info())
print(df.duplicated().sum())

le = LabelEncoder()
df["Stress_Level"] = le.fit_transform(df["Stress_Level"])

X = df.drop(columns=["Student_ID", "Final_Marks"])
Y = df["Final_Marks"]

X_train, X_test, Y_train, Y_test = train_test_split(
    X, Y, test_size=0.2, random_state=42
)

sc=MinMaxScaler()

X_train=sc.fit_transform(X_train)
X_test=sc.transform(X_test)

joblib.dump(X_train,"x_train.pkl")
joblib.dump(X_test,"x_test.pkl")
joblib.dump(Y_train,"y_train.pkl")
joblib.dump(Y_test,"y_test.pkl")
feature_columns=X.columns.tolist()
joblib.dump(sc,"scaler.pkl")
joblib.dump(feature_columns,"columns.pkl")
