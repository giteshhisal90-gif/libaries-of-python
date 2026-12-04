from sklearn.metrics import mean_absolute_error,mean_squared_error
import numpy as np

# real scores
real_scores = [90,60,70,80,90]

# predicted scores
predicted_scores = [80,70,60,90,100]

mae = mean_absolute_error(real_scores, predicted_scores)
mse = mean_squared_error(real_scores, predicted_scores)

rmse = np.sqrt(mse)

print("Mean Absolute Error:", mae)
print("Mean Squared Error:", mse)
print("Root Mean Squared Error:", rmse)

