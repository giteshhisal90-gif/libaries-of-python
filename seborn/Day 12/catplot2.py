import matplotlib.pyplot as plt
import seaborn as sns

data = sns.load_dataset("tips").head(20)

sns.catplot(x='tip',y='size',hue='sex',data=data,palette='BuPu')
plt.show()
