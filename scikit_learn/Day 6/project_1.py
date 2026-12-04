import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error
import numpy as np

data = pd.read_csv('Day 6\\student_performance_dataset_with_study_hours.csv')

x = data[['Study_Hours']]
y = data['Total_Score']

model = LinearRegression()
model.fit(x,y)

predicted_scores = model.predict(x)

mae = mean_absolute_error(y, predicted_scores)
mse = mean_squared_error(y, predicted_scores)
rmse = np.sqrt(mse)

print("Mean Absolute Error:", mae)
print("Mean Squared Error:", mse) 
print("Root Mean Squared Error:", rmse)

new_study_hours = float(input("Enter the number of study hours: "))
new_prediction = model.predict([[new_study_hours]])[0]
print(f"Predicted final score for {new_study_hours} study hours is: {new_prediction}")