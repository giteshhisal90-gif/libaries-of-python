import matplotlib.pyplot as plt
import seaborn as sns

var = sns.load_dataset('tips')

sns.stripplot(x='day', y='total_bill', data=var,hue='sex',linewidth=1,jitter=True)
plt.show()