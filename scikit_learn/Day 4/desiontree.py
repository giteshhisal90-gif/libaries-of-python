from sklearn.tree import DecisionTreeClassifier

model = DecisionTreeClassifier()

x = [
  [8,9],
  [8,7],
  [9,8],
  [8,6],
  [7,9]
]

y = [1,1,1,0,0]

model.fit(x,y)

weight = float(input("Enter the weight of the fruit: "))
color = float(input("Enter the color of the fruit: "))

predicted_result = model.predict([[weight,color]])[0]

if predicted_result == 1:
    print("The fruit is an apple.")
else: 
    print("The fruit is an Orange.")