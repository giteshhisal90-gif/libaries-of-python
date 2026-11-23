import matplotlib.pyplot as plt
import seaborn as sns

var = sns.load_dataset('tips')

m={'Male':'o','Female':'>'}
sns.stripplot(x='day', y='total_bill', data=var,hue='sex',marker=m)
plt.show()