import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error,r2_score
import numpy as np
import matplotlib.pyplot as plt

# load data set
data = pd.read_csv('Day 6\\student_performance_dataset_with_study_hours.csv')

# input and output

x = data[['Study_Hours']]
y = data['Total_Score']

# train model
model = LinearRegression()
model.fit(x, y)
predicted_scores = model.predict(x)

mae = mean_absolute_error(y, predicted_scores)
mse = mean_squared_error(y, predicted_scores)
rmse = np.sqrt(mse)
r2 = r2_score(y, predicted_scores)


print("Mean Absolute Error:", round(mae, 2))
print("Mean Squared Error:", round(mse, 2))
print("Root Mean Squared Error:", round(rmse, 2))
print("R-squared:", round(r2, 2))

# histogram
plt.figure(figsize = (10,5))
plt.hist(data['Total_Score'],bins = 30, color = 'skyblue', edgecolor = 'black')
plt.title('Distribution of Total Scores')
plt.xlabel("Total Scores")
plt.ylabel("Students Count")
plt.grid(True)
plt.show()


# scatter + regression line
plt.figure(figsize = (10,5))
plt.scatter(x,y,color = 'blue', label = 'Actual Scores')
plt.plot(x ,predicted_scores, color = 'red', label = 'Regression Line')
plt.title("Study Hours vs Total Scores")
plt.xlabel("Study Hours")
plt.ylabel("Total Scores")
plt.legend()
plt.grid(True)
plt.show()

new_study_hours = float(input("Enter the number of study hours: "))
new_prediction = model.predict([[new_study_hours]])[0]
print(f"Predicted final score for {new_study_hours} study hours is: {round(new_prediction, 2)}")

