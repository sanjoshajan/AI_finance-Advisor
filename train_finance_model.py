import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
import joblib
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv('finance_data.csv')

# Features & Target
X = df[['Income', 'Rent', 'Food', 'Shopping', 'Entertainment', 'Bills', 'Investments']]
y = df['Savings']

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Model
model = LinearRegression()
model.fit(X_train, y_train)

# Evaluation
y_pred = model.predict(X_test)
print("MAE:", mean_absolute_error(y_test, y_pred))
print("R²:", r2_score(y_test, y_pred))

# Save model
joblib.dump(model, 'finance_model.joblib')
print("✅ Model saved as finance_model.joblib")

# Optional: Visualize actual vs predicted
sns.scatterplot(x=y_test, y=y_pred)
plt.xlabel("Actual Savings")
plt.ylabel("Predicted Savings")
plt.title("Actual vs Predicted Savings")
plt.savefig("finance_predicted_vs_actual.png")
