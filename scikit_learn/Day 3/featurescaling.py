# standared scaler

from sklearn.preprocessing import MinMaxScaler, StandardScaler

scalar = StandardScaler()
x_scaled = scalar.fit_transform()

scalar = MinMaxScaler()
x_scaled = scalar.fit_transform()

