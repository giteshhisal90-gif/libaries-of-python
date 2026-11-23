import matplotlib.pyplot as plt
import seaborn as sns

data = sns.load_dataset("tips").head(20)
# print(data.head())

sns.catplot(x="tip",y="size",data = data)

plt.show()