"""MONTH 07 - LESSON 01: INTRODUCTION TO NEURAL NETWORKS"""
import math

def sigmoid(x):
    return 1 / (1 + math.exp(-x))

def artificial_neuron(inputs, weights, bias):
    if len(inputs) != len(weights):
        raise ValueError("Inputs and weights must have equal lengths")
    z = sum(x * w for x, w in zip(inputs, weights)) + bias
    return z, sigmoid(z)

def main():
    inputs = [0.8, 0.4, 0.9]
    weights = [0.5, 0.3, 0.7]
    bias = 0.2
    z, output = artificial_neuron(inputs, weights, bias)
    print("ARTIFICIAL NEURON - LESSON 01")
    print("-" * 40)
    print("Inputs:", inputs)
    print("Weights:", weights)
    print("Bias:", bias)
    print("Weighted sum:", round(z, 4))
    print("Sigmoid output:", round(output, 4))
    print("Prediction:", "ACTIVE" if output >= 0.5 else "INACTIVE")

if __name__ == "__main__":
    main()
