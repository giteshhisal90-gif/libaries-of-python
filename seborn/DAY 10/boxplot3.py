import matplotlib.pyplot as plt
import seaborn as sns

var = sns.load_dataset('tips')
sns.set_style('whitegrid')
sns.boxenplot(x=var['total_bill'])
plt.show()