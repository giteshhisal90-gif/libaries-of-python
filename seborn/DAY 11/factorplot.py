import matplotlib.pyplot as plt
import seaborn as sns

var = sns.load_dataset('tips')


sns.catplot(x='day', y='total_bill', data=var,kind = "box")
plt.show()