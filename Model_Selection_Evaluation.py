
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import joblib
import numpy as np
import matplotlib.pyplot as plt
import joblib

X_train = joblib.load("x_train.pkl")
X_test = joblib.load("x_test.pkl")
Y_train = joblib.load("y_train.pkl")
Y_test = joblib.load("y_test.pkl")

sc = joblib.load("scaler.pkl")
feature_columns = joblib.load("columns.pkl")

model = LinearRegression()

model.fit(X_train, Y_train)

predict = model.predict(X_test)

mae = mean_absolute_error(Y_test, predict)
mse = mean_squared_error(Y_test, predict)
rmse = np.sqrt(mse)
r2 = r2_score(Y_test, predict)

print("MAE:", mae)
print("MSE:", mse)
print("RMSE:", rmse)
print("R2 Score:", r2)

results = pd.DataFrame({
    "Actual_Marks": Y_test,
    "Predicted_Marks": predict
})

print(results.head(10))

plt.figure(figsize=(8,5))
plt.scatter(Y_test,predict,alpha=0.7,label="predictions")

plt.plot(
    [0,100],
    [0,100],
    color="red",
    linestyle="--",
    label="perfect_prediction"
)
plt.xlabel("Actual Marks")
plt.ylabel("predicted marks")
plt.title("Actual vs Predicted Marks")
plt.legend()
plt.grid(True)
plt.show()

joblib.dump(model,"model.pkl")
print("model saved succesfully")