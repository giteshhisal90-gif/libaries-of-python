import matplotlib.pyplot as plt
import seaborn as sns

var = sns.load_dataset('tips')

sns.stripplot(y='total_bill', data=var)
plt.show()