
# ============================================================
# DAY 03: ACTIVATION FUNCTIONS IN NEURAL NETWORKS
# AI SYSTEMS ENGINEERING - MONTH 07
# ============================================================

import numpy as np
import matplotlib.pyplot as plt

# 1. INPUT DATA
x = np.linspace(-5, 5, 300)

# 2. SIGMOID
def sigmoid(x):
    return 1 / (1 + np.exp(-np.clip(x, -500, 500)))

# 3. RELU
def relu(x):
    return np.maximum(0, x)

# 4. LEAKY RELU
def leaky_relu(x, alpha=0.01):
    return np.where(x > 0, x, alpha * x)

# 5. TANH
def tanh(x):
    return np.tanh(x)

# 6. SOFTMAX
def softmax(x):
    exp_x = np.exp(x - np.max(x))
    return exp_x / np.sum(exp_x)

# 7. GELU (TANH APPROXIMATION)
def gelu(x):
    return 0.5 * x * (1 + np.tanh(
        np.sqrt(2 / np.pi) * (x + 0.044715 * x**3)
    ))

# 8. SILU / SWISH
def silu(x):
    return x * sigmoid(x)

# 9. ELU
def elu(x, alpha=1.0):
    return np.where(x > 0, x, alpha * (np.exp(x) - 1))

# 10. PRELU
def prelu(x, alpha=0.1):
    return np.where(x > 0, x, alpha * x)

# 11. MISH
def mish(x):
    return x * np.tanh(np.logaddexp(0, x))

# 12. SIGMOID DERIVATIVE
def sigmoid_derivative(x):
    s = sigmoid(x)
    return s * (1 - s)

# 13. RELU DERIVATIVE
def relu_derivative(x):
    return np.where(x > 0, 1, 0)

# 14. TANH DERIVATIVE
def tanh_derivative(x):
    return 1 - np.tanh(x)**2

# 15. DISPLAY ACTIVATION RESULTS
print("=" * 55)
print("DAY 03: ACTIVATION FUNCTIONS")
print("=" * 55)

sample = np.array([-3, -1, 0, 1, 3])

for name, function in [
    ("Sigmoid", sigmoid),
    ("ReLU", relu),
    ("Leaky ReLU", leaky_relu),
    ("Tanh", tanh),
    ("GELU", gelu),
    ("SiLU", silu),
    ("ELU", elu),
    ("PReLU", prelu),
    ("Mish", mish)
]:
    print(f"{name:12}: {np.round(function(sample), 4)}")

# 16. SOFTMAX EXPERIMENT
scores = np.array([2.0, 1.0, 0.1])
probabilities = softmax(scores)

print("\nSOFTMAX CLASSIFICATION")
for label, probability in zip(
    ["Cat", "Dog", "Bird"], probabilities
):
    print(f"{label}: {probability:.4f}")

# 17. ARTIFICIAL NEURON
inputs = np.array([0.8, 0.4, 0.9])
weights = np.array([0.5, 0.3, 0.7])
bias = 0.2

z = np.dot(inputs, weights) + bias
output = sigmoid(z)

print("\nARTIFICIAL NEURON")
print("Weighted sum:", round(z, 4))
print("Sigmoid output:", round(output, 4))

# 18. VISUALIZE ACTIVATION FUNCTIONS
functions = [
    ("Sigmoid", sigmoid),
    ("ReLU", relu),
    ("Leaky ReLU", leaky_relu),
    ("Tanh", tanh),
    ("GELU", gelu),
    ("SiLU", silu),
    ("ELU", elu),
    ("PReLU", prelu),
    ("Mish", mish)
]

fig, axes = plt.subplots(3, 3, figsize=(15, 12))

for ax, (name, function) in zip(axes.flat, functions):
    ax.plot(x, function(x), label=name)
    ax.axhline(0, color="black", linewidth=0.7)
    ax.axvline(0, color="black", linewidth=0.7)
    ax.set_title(name)
    ax.set_xlabel("Input")
    ax.set_ylabel("Output")
    ax.grid(True)
    ax.legend()

plt.suptitle("DAY 03: ACTIVATION FUNCTIONS", fontsize=17)
plt.tight_layout()
plt.savefig("day03_activation_functions.png", dpi=150)
plt.show()

# 19. DERIVATIVE VISUALIZATION
plt.figure(figsize=(10, 5))
plt.plot(x, sigmoid_derivative(x), label="Sigmoid derivative")
plt.plot(x, relu_derivative(x), label="ReLU derivative")
plt.plot(x, tanh_derivative(x), label="Tanh derivative")
plt.title("Activation Function Derivatives")
plt.xlabel("Input")
plt.ylabel("Derivative")
plt.grid(True)
plt.legend()
plt.savefig("day03_derivatives.png", dpi=150)
plt.show()

# 20. COMPLETION
print("\nDAY 03 COMPLETED SUCCESSFULLY!")
print("Activation functions implemented: 9")
print("Artificial neuron tested: YES")
print("Mathematical derivatives tested: YES")
print("Graphs generated: YES")
