import matplotlib.pyplot as plt
import seaborn as sns

var = sns.load_dataset('tips')
sns.set_style('whitegrid')
sns.boxenplot(x='day', y='total_bill', data=var,hue="sex",color='g')
plt.show()