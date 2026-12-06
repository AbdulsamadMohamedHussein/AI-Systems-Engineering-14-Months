
# ============================================================
# DAY 04: BACKPROPAGATION AND GRADIENT DESCENT
# AI SYSTEMS ENGINEERING - MONTH 07
# ============================================================

import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# 1. ACTIVATION FUNCTION
def sigmoid(x):
    return 1 / (1 + np.exp(-np.clip(x, -500, 500)))

# 2. SIGMOID DERIVATIVE
def sigmoid_derivative(x):
    s = sigmoid(x)
    return s * (1 - s)

# 3. LOSS FUNCTION
def mse_loss(y_true, y_pred):
    return np.mean((y_true - y_pred) ** 2)

# 4. TRAINING DATA: XOR PROBLEM
X = np.array([
    [0, 0],
    [0, 1],
    [1, 0],
    [1, 1]
])

y = np.array([[0], [1], [1], [0]])

# 5. INITIALIZE NETWORK PARAMETERS
input_size = 2
hidden_size = 4
output_size = 1

W1 = np.random.randn(input_size, hidden_size) * 0.5
b1 = np.zeros((1, hidden_size))

W2 = np.random.randn(hidden_size, output_size) * 0.5
b2 = np.zeros((1, output_size))

learning_rate = 0.5
epochs = 10000
loss_history = []

# 6. TRAINING LOOP
for epoch in range(epochs):

    # FORWARD PROPAGATION
    z1 = X @ W1 + b1
    a1 = sigmoid(z1)

    z2 = a1 @ W2 + b2
    a2 = sigmoid(z2)

    # CALCULATE LOSS
    loss = mse_loss(y, a2)
    loss_history.append(loss)

    # BACKPROPAGATION
    m = len(X)

    dz2 = (2 / m) * (a2 - y) * sigmoid_derivative(z2)

    dW2 = a1.T @ dz2
    db2 = np.sum(dz2, axis=0, keepdims=True)

    dz1 = (dz2 @ W2.T) * sigmoid_derivative(z1)

    dW1 = X.T @ dz1
    db1 = np.sum(dz1, axis=0, keepdims=True)

    # UPDATE WEIGHTS
    W2 -= learning_rate * dW2
    b2 -= learning_rate * db2

    W1 -= learning_rate * dW1
    b1 -= learning_rate * db1

    if epoch % 1000 == 0:
        print(f"Epoch {epoch}: Loss = {loss:.6f}")

# 7. FINAL PREDICTIONS
z1 = X @ W1 + b1
a1 = sigmoid(z1)
z2 = a1 @ W2 + b2
predictions = sigmoid(z2)

print("\nFINAL XOR PREDICTIONS")
for inputs, prediction, target in zip(X, predictions, y):
    print(
        f"Input: {inputs} | "
        f"Prediction: {prediction[0]:.4f} | "
        f"Target: {target[0]}"
    )

# 8. TRAINING LOSS GRAPH
plt.figure(figsize=(10, 5))
plt.plot(loss_history)
plt.title("Neural Network Training Loss")
plt.xlabel("Epoch")
plt.ylabel("Mean Squared Error")
plt.grid(True)
plt.savefig("day04_training_loss.png", dpi=150)
plt.show()

# 9. GRADIENT DESCENT DEMONSTRATION
weights = np.linspace(-5, 5, 100)
loss_curve = (weights - 2) ** 2

plt.figure(figsize=(10, 5))
plt.plot(weights, loss_curve)
plt.title("Gradient Descent Optimization")
plt.xlabel("Weight")
plt.ylabel("Loss")
plt.grid(True)
plt.savefig("day04_gradient_descent.png", dpi=150)
plt.show()

# 10. COMPLETION REPORT
print("\n" + "=" * 50)
print("DAY 04 COMPLETED SUCCESSFULLY")
print("=" * 50)
print("Forward propagation: COMPLETED")
print("Backpropagation: COMPLETED")
print("Gradient descent: COMPLETED")
print("XOR learning experiment: COMPLETED")
print("Training loss graph: GENERATED")
print("Neural network training: FINISHED")
