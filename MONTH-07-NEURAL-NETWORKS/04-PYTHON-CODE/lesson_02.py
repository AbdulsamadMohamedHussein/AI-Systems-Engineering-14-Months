"""MONTH 07 - LESSON 02: PERCEPTRONS"""
from typing import Sequence

class Perceptron:
    """A simple binary perceptron classifier."""
    def __init__(self, learning_rate=0.1):
        self.weights = [0.1, 0.1]
        self.bias = -0.2
        self.learning_rate = learning_rate

    def weighted_sum(self, inputs: Sequence[float]) -> float:
        return sum(x*w for x,w in zip(inputs,self.weights)) + self.bias

    def predict(self, inputs):
        return 1 if self.weighted_sum(inputs) > 0 else 0

    def train(self, features, labels, epochs=50):
        for epoch in range(epochs):
            errors = 0
            for inputs, target in zip(features, labels):
                prediction = self.predict(inputs)
                error = target - prediction
                if error != 0:
                    errors += 1
                    for i in range(len(self.weights)):
                        self.weights[i] += self.learning_rate * error * inputs[i]
                    self.bias += self.learning_rate * error
            print(f"Epoch {epoch+1}: errors={errors}, weights={self.weights}, bias={self.bias:.2f}")
            if errors == 0:
                print("Training converged!")
                return
        print("Maximum epochs reached.")

def main():
    # AND gate training dataset
    features = [[0,0],[0,1],[1,0],[1,1]]
    labels = [0,0,0,1]
    model = Perceptron()
    print("PERCEPTRON TRAINING - AND GATE")
    print("=" * 55)
    model.train(features, labels)
    print("\\nFINAL PREDICTIONS")
    print("-" * 55)
    for inputs, target in zip(features, labels):
        print(f"Input: {inputs} | Expected: {target} | Predicted: {model.predict(inputs)} | Weighted sum: {model.weighted_sum(inputs):.2f}")
    print("\\nFinal weights:", model.weights)
    print("Final bias:", model.bias)

if __name__ == "__main__":
    main()
