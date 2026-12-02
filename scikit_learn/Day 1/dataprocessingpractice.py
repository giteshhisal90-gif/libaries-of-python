import pandas as pd

data = {"Students" : [],
        "Attendance" : [70,20,None,80,None,92],
        "Marks":[91,None,85,90,None,84]}
"Gitesh","Om","Pratik","Shubham","Aditya","Aryan"
df = pd.DataFrame(data)
print(df)

print("\n Student data missed :")

print(df.isnull().sum())

print("\n Student data Which not missed :")
df_drop =  df.dropna()
print(df_drop)

print("\n Data which is handaled missing valu")

df["Attendance"] = df["Attendance"].fillna(df["Attendance"].mean())
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())

print(df)