import matplotlib.pyplot as plt
import seaborn as sns

data = sns.load_dataset('tips')
# print(data)

sns.set_style("darkgrid")
sns.barplot(x="day",y="total_bill",data=data,hue="sex")
plt.show()
