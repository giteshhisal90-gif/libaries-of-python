import matplotlib.pyplot as plt
import seaborn as sns

var = sns.load_dataset("tips")


sns.set_context("poster",font_scale=0.5)

sns.barplot(x="day",y="total_bill",data=var,hue="sex",palette="cool")

plt.show()