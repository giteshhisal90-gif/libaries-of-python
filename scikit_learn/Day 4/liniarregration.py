from sklearn.linear_model import LinearRegression

model = LinearRegression()

x = [[5], [10], [15], [20], [25]]
y = [50, 60, 70, 80, 90]

model.fit(x,y)

hours = float(input("Enter the number of study hours:"))


predicted_marks = model.predict([[hours]])

print(f"predicted marks for {hours} study hours is: {predicted_marks}")