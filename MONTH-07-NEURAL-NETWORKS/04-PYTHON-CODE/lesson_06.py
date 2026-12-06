
"""
MONTH 07 - NEURAL NETWORKS
LESSON 06: GRADIENT DESCENT AND OPTIMIZATION

Topics:
1. What is gradient descent?
2. Mean Squared Error (MSE)
3. Calculating gradients
4. Updating weights and bias
5. Learning rate
6. Training a simple regression model
7. Visualizing the learning process
"""

import math

# ==========================================
# 1. TRAINING DATA
# ==========================================

X = [1, 2, 3, 4, 5, 6]
Y = [3, 5, 7, 9, 11, 13]

# Target relationship: y = 2x + 1

# ==========================================
# 2. MODEL PARAMETERS
# ==========================================

weight = 0.0
bias = 0.0

learning_rate = 0.01
epochs = 1000

loss_history = []

# ==========================================
# 3. PREDICTION FUNCTION
# ==========================================

def predict(x, w, b):
    return w * x + b


# ==========================================
# 4. MEAN SQUARED ERROR
# ==========================================

def calculate_loss():
    total_error = 0

    for x, actual in zip(X, Y):
        predicted = predict(x, weight, bias)
        total_error += (predicted - actual) ** 2

    return total_error / len(X)


# ==========================================
# 5. GRADIENT DESCENT TRAINING
# ==========================================

print("GRADIENT DESCENT TRAINING")
print("=" * 45)

for epoch in range(epochs):

    weight_gradient = 0
    bias_gradient = 0

    for x, actual in zip(X, Y):

        predicted = predict(x, weight, bias)
        error = predicted - actual

        weight_gradient += 2 * x * error / len(X)
        bias_gradient += 2 * error / len(X)

    # Update parameters
    weight -= learning_rate * weight_gradient
    bias -= learning_rate * bias_gradient

    loss = calculate_loss()
    loss_history.append(loss)

    if epoch % 100 == 0:
        print(
            f"Epoch {epoch:4d} | "
            f"Weight: {weight:.4f} | "
            f"Bias: {bias:.4f} | "
            f"Loss: {loss:.6f}"
        )

# ==========================================
# 6. FINAL MODEL
# ==========================================

print("\nTRAINING COMPLETED")
print("=" * 45)

print(f"Final weight: {weight:.4f}")
print(f"Final bias:   {bias:.4f}")
print(f"Final loss:   {calculate_loss():.6f}")

# ==========================================
# 7. TEST PREDICTIONS
# ==========================================

print("\nMODEL PREDICTIONS")
print("-" * 45)

for x, actual in zip(X, Y):
    result = predict(x, weight, bias)

    print(
        f"Input: {x:2d} | "
        f"Actual: {actual:5.2f} | "
        f"Predicted: {result:7.4f}"
    )

# ==========================================
# 8. TEST A NEW INPUT
# ==========================================

new_input = 10
new_prediction = predict(new_input, weight, bias)

print("\nNEW INPUT PREDICTION")
print(f"Input: {new_input}")
print(f"Prediction: {new_prediction:.4f}")

# ==========================================
# 9. LOSS IMPROVEMENT
# ==========================================

print("\nLOSS ANALYSIS")

print(f"Initial loss: {loss_history[0]:.6f}")
print(f"Final loss:   {loss_history[-1]:.6f}")

if loss_history[-1] < loss_history[0]:
    print("SUCCESS: Model loss decreased.")
else:
    print("WARNING: Model did not improve.")

# ==========================================
# 10. OPTIONAL GRAPH
# ==========================================

try:
    import matplotlib.pyplot as plt

    plt.plot(loss_history)
    plt.title("Gradient Descent - Loss Reduction")
    plt.xlabel("Training Epoch")
    plt.ylabel("Mean Squared Error")
    plt.grid(True)
    plt.show()

except ImportError:
    print("\nMatplotlib not installed.")
    print("Install using: python -m pip install matplotlib")

print("\nLESSON 06 COMPLETED!")
