import matplotlib.pyplot as plt
import seaborn as sns

var = sns.load_dataset("tips")

sns.set_style("white")

plt.figure(figsize=(12,5))
sns.barplot(x="day",y="total_bill",data=var)

plt.show()
