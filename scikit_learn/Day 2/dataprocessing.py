from sklearn.preprocessing import LabelEncoder

import pandas as pd

df = pd.read_csv("Day 2/student_data_processing.csv")

df_labal = df.copy()

le = LabelEncoder()
df_labal['Gender_Encoded'] = le.fit_transform(df_labal['gender'])

df_labal['Passed_Encoded'] = le.fit_transform(df_labal['passed'])

print("\nLabel Encoded Data")
print(df_labal[['name','gender','Gender_Encoded','passed','Passed_Encoded']])

# one hot encoding
df_encoded = pd.get_dummies(df_labal,columns=['city'])

print("\n\n\n one-hot encoded deta (city)\n")
print(df_encoded)