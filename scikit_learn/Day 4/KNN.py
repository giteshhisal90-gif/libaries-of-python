from sklearn.neighbors import  KNeighborsClassifier

model = KNeighborsClassifier(n_neighbors=3)

x = [
  [180,10],
  [160,9.7],
  [170,8.7],
  [190,9.5],
  [200,7],
  [190,6.7]

]

y = [1, 0, 0, 1, 1, 0]  # Binary target variable for KNN classification

model.fit(x,y)

weight = float(input("Enter the weight of the fruite (gm):"))
size = float(input("Enter the size of the fruite (cm):"))

predicted_result = model.predict([[weight, size]])[0]

if predicted_result == 1:
  print(f"Predicted result for weight {weight} and size {size} is: Apple")

else:
  print(f"Predicted result for weight {weight} and size {size} is: Orange")

