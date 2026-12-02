import pandas as pd

data = {"names" : ["Gitesh","Om","shubham","Pratik","vinod"],
        "Age":[20,19,None,18,None],
        "Salary":[3500000,200000,1800000,None,None]}

df = pd.DataFrame(data)
print("Original Data set : ")

# print(df)


print(df.isnull().sum())

df_drop = df.dropna()
print(df_drop)


df["Age"] = df["Age"].fillna(df["Age"].mean())

df["Salary"] = df["Salary"].fillna(df["Salary"].mean())


pd.set_option('display.float_format', '{:.2f}'.format)

print(df)