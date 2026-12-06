
# ============================================================
# LESSON 07 - PART 3
# BACKPROPAGATION FROM SCRATCH USING NUMPY
# AI SYSTEMS ENGINEERING - MONTH 07
# ============================================================

import numpy as np

np.random.seed(42)

# 1. XOR TRAINING DATA
X = np.array([
    [0, 0],
    [0, 1],
    [1, 0],
    [1, 1]
], dtype=float)

Y = np.array([
    [0],
    [1],
    [1],
    [0]
], dtype=float)

# 2. NETWORK CONFIGURATION
INPUT_SIZE = 2
HIDDEN_SIZE = 8
OUTPUT_SIZE = 1
LEARNING_RATE = 0.8
EPOCHS = 10000

# 3. INITIALIZE WEIGHTS AND BIASES
W1 = np.random.randn(INPUT_SIZE, HIDDEN_SIZE) * 0.5
b1 = np.zeros((1, HIDDEN_SIZE))

W2 = np.random.randn(HIDDEN_SIZE, OUTPUT_SIZE) * 0.5
b2 = np.zeros((1, OUTPUT_SIZE))

# 4. SIGMOID ACTIVATION
def sigmoid(x):
    return 1 / (1 + np.exp(-np.clip(x, -500, 500)))

# 5. BINARY CROSS-ENTROPY LOSS
def calculate_loss(y, prediction):
    epsilon = 1e-8
    prediction = np.clip(prediction, epsilon, 1 - epsilon)
    return -np.mean(
        y * np.log(prediction)
        + (1 - y) * np.log(1 - prediction)
    )

# 6. TRAINING HEADER
print("=" * 55)
print("BACKPROPAGATION - XOR NEURAL NETWORK")
print("=" * 55)
print("Training examples:", len(X))
print("Hidden neurons:", HIDDEN_SIZE)
print("Learning rate:", LEARNING_RATE)
print()

# 7. TRAINING LOOP
for epoch in range(EPOCHS):

    # FORWARD PROPAGATION
    Z1 = X @ W1 + b1
    A1 = sigmoid(Z1)

    Z2 = A1 @ W2 + b2
    A2 = sigmoid(Z2)

    # CALCULATE LOSS
    loss = calculate_loss(Y, A2)

    # BACKPROPAGATION: OUTPUT LAYER
    m = len(X)
    dZ2 = (A2 - Y) / m
    dW2 = A1.T @ dZ2
    db2 = np.sum(dZ2, axis=0, keepdims=True)

    # BACKPROPAGATION: HIDDEN LAYER
    dA1 = dZ2 @ W2.T
    dZ1 = dA1 * A1 * (1 - A1)
    dW1 = X.T @ dZ1
    db1 = np.sum(dZ1, axis=0, keepdims=True)

    # UPDATE PARAMETERS
    W2 -= LEARNING_RATE * dW2
    b2 -= LEARNING_RATE * db2
    W1 -= LEARNING_RATE * dW1
    b1 -= LEARNING_RATE * db1

    # DISPLAY TRAINING PROGRESS
    if epoch % 1000 == 0:
        print(f"Epoch {epoch:5d} | Loss: {loss:.6f}")

# 8. FINAL FORWARD PROPAGATION
A1 = sigmoid(X @ W1 + b1)
predictions = sigmoid(A1 @ W2 + b2)

# 9. DISPLAY FINAL RESULTS
print("\n" + "=" * 55)
print("FINAL XOR PREDICTIONS")
print("=" * 55)

for inputs, prediction, target in zip(X, predictions, Y):
    result = int(prediction[0] >= 0.5)
    print(
        f"Input: {inputs.astype(int)} | "
        f"Output: {prediction[0]:.4f} | "
        f"Prediction: {result} | "
        f"Expected: {int(target[0])}"
    )

# 10. TRAINING SUMMARY
final_loss = calculate_loss(Y, predictions)

print("\n" + "=" * 55)
print("TRAINING COMPLETED")
print("=" * 55)
print("Final loss:", round(final_loss, 6))
print("All predictions correct:",
      np.array_equal((predictions >= 0.5).astype(int), Y.astype(int)))
print("Backpropagation implementation successful!")
print("=" * 55)
