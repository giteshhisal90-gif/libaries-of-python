from sklearn.linear_model import LogisticRegression

model = LogisticRegression()

x = [[5], [10], [15], [20], [25]]
y = [0, 0, 0, 1, 1]  # Binary target variable for logistic regression

model.fit(x,y)

hours = float(input("Enter the number of study hours:"))

predicted_result = model.predict([[hours]])[0]


if predicted_result == 1:
  print(f"Predicted result for {hours} study hours is: Pass")

else:
  print(f"Predicted result for {hours} study hours is: Fail")