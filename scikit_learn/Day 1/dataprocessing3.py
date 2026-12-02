import pandas as pd

data = {"Name" : ["Gitesh","Om","Pratik","Shubham","Aditya","Aryan"],
        "salary":[35000,None,22000,23000,None,30000]}

df = pd.DataFrame(data)
print(df)

print("\n\n Data which is missing")
print(df.isnull().sum())

print("\n\n Data which has no misssing valuess")
df_drop = df.dropna()
print(df_drop)


print("\n\n data with handaling missing values")

df["salary"] = df["salary"].fillna(df["salary"].mean())

pd.set_option('display.float_format', '{:.2f}'.format)

print(df)