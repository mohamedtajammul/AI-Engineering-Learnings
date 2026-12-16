
from sklearn.tree import DecisionTreeClassifier

# Historical transaction data
# Features:
# 1. Transaction amount
# 2. Number of transactions in the last hour

X = [
    [500, 1],
    [1000, 2],
    [2000, 1],
    [5000, 3],
    [10000, 2],
    [15000, 4],
    [90000, 3],
    [120000, 12],
    [150000, 15],
    [200000, 10],
    [180000, 20],
    [80000, 15],
]

# Labels: 0 = Legitimate, 1 = Fraud
y = [
    0, 0, 0, 0, 0, 0,
    0, 1, 1, 1, 1, 1
]

# Create the ML model
model = DecisionTreeClassifier(random_state=42)

# Train the model using historical data
model.fit(X, y)

# New, previously unseen transactions
new_transactions = [
    [3000, 2],
    [175000, 18],
    [85000, 14],
]

# Ask the trained model to make predictions
predictions = model.predict(new_transactions)

for transaction, prediction in zip(new_transactions, predictions):
    result = "Fraud" if prediction == 1 else "Legitimate"
    print(f"Transaction: {transaction} -> {result}")
