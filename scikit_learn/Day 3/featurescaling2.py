import pandas as pd
from sklearn.preprocessing import StandardScaler,MinMaxScaler
from sklearn.model_selection import train_test_split

data = {
  "Study_hours":[5, 10, 15, 20, 25],
  "Scores":[50, 60, 70, 80, 90]
}

df = pd.DataFrame(data)

# standard scaler

standard_scalar = StandardScaler()
standard_scaled = standard_scalar.fit_transform(df)

print("\nStandard Scaled Data")
print(pd.DataFrame(standard_scaled, columns=["Study_hours", "Scores"]))

minmax_scalar = MinMaxScaler()
minmax_scaled = minmax_scalar.fit_transform(df)

print("\nMin-Max Scaled Data")
print(pd.DataFrame(minmax_scaled,columns = ["Study_hours", "Scores"]))


x = df[['Study_hours']]
y=df['Scores']

# 80% data used for training and 20% data for tesst
x_train,x_test,y_train,y_test = train_test_split(x,y,test_size=0.2,random_state=42)

print("\nTraining Data")
print(x_train)

print("\nTesting Data")
print(x_test)