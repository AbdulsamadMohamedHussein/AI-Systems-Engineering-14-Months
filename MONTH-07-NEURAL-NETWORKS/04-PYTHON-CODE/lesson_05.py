
# ============================================================
# DAY 05: VANISHING AND EXPLODING GRADIENTS
# AI SYSTEMS ENGINEERING - MONTH 07
# ============================================================

import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# 1. SIMULATE VANISHING GRADIENTS
def vanishing_gradients(layers, gradient=1.0):
    values = []
    for _ in range(layers):
        gradient *= 0.2
        values.append(gradient)
    return values

# 2. SIMULATE EXPLODING GRADIENTS
def exploding_gradients(layers, gradient=1.0):
    values = []
    for _ in range(layers):
        gradient *= 2.0
        values.append(gradient)
    return values

# 3. GRADIENT CLIPPING
def gradient_clipping(gradients, threshold=1.0):
    norm = np.linalg.norm(gradients)
    if norm > threshold:
        gradients = gradients * (threshold / norm)
    return gradients

# 4. XAVIER INITIALIZATION
def xavier_init(fan_in, fan_out):
    limit = np.sqrt(6 / (fan_in + fan_out))
    return np.random.uniform(-limit, limit, (fan_in, fan_out))

# 5. HE INITIALIZATION
def he_init(fan_in, fan_out):
    return np.random.randn(fan_in, fan_out) * np.sqrt(2 / fan_in)

# 6. GENERATE GRADIENT DATA
layers = 20
vanishing = vanishing_gradients(layers)
exploding = exploding_gradients(layers)

print("=" * 55)
print("DAY 05: GRADIENT PROBLEMS")
print("=" * 55)

print("\nVANISHING GRADIENTS")
for i, value in enumerate(vanishing):
    print(f"Layer {i+1:02}: {value:.10f}")

print("\nEXPLODING GRADIENTS")
for i, value in enumerate(exploding):
    print(f"Layer {i+1:02}: {value:.4f}")

# 7. TEST GRADIENT CLIPPING
gradients = np.array([10.0, 20.0, 30.0])
clipped = gradient_clipping(gradients.copy())

print("\nGRADIENT CLIPPING")
print("Original:", gradients)
print("Clipped:", clipped)
print("New norm:", np.linalg.norm(clipped))

# 8. COMPARE INITIALIZATION METHODS
xavier = xavier_init(100, 50)
he = he_init(100, 50)

print("\nWEIGHT INITIALIZATION")
print("Xavier variance:", np.var(xavier))
print("He variance:", np.var(he))

# 9. VISUALIZE GRADIENT FLOW
plt.figure(figsize=(11, 5))
plt.plot(range(1, layers+1), vanishing, marker="o",
         label="Vanishing gradients")
plt.plot(range(1, layers+1), exploding, marker="s",
         label="Exploding gradients")
plt.yscale("log")
plt.xlabel("Network Layer")
plt.ylabel("Gradient Magnitude (log scale)")
plt.title("Vanishing vs Exploding Gradients")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig("day05_gradient_problems.png", dpi=150)
plt.show()

# 10. VISUALIZE INITIALIZATION
plt.figure(figsize=(10, 5))
plt.hist(xavier.flatten(), bins=40, alpha=0.6,
         label="Xavier")
plt.hist(he.flatten(), bins=40, alpha=0.6,
         label="He")
plt.title("Weight Initialization Distributions")
plt.xlabel("Weight Value")
plt.ylabel("Frequency")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("day05_initialization.png", dpi=150)
plt.show()

# 11. COMPLETION REPORT
print("\n" + "=" * 55)
print("DAY 05 COMPLETED SUCCESSFULLY!")
print("=" * 55)
print("Vanishing gradients: DEMONSTRATED")
print("Exploding gradients: DEMONSTRATED")
print("Gradient clipping: TESTED")
print("Xavier initialization: TESTED")
print("He initialization: TESTED")
print("Visualization: GENERATED")
