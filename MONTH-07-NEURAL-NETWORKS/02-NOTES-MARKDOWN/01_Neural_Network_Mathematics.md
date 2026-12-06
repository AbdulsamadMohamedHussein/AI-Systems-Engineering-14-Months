# 01 - MATHEMATICAL FOUNDATIONS OF NEURAL NETWORKS

## 1. Introduction

Neural networks are mathematical computational systems.
Their operations depend on linear algebra, calculus,
probability and numerical optimization.

Understanding these subjects makes it easier to understand
how a network transforms inputs into predictions.

## 2. Scalars, vectors and matrices

### Scalar

A scalar is one numerical value.

Example:

\[
x=5
\]

### Vector

A vector is an ordered collection of numerical values.

\[
\mathbf{x}=
\begin{bmatrix}
2\\
4\\
6
\end{bmatrix}
\]

Vectors commonly represent input features.

### Matrix

A matrix is a rectangular arrangement of values.

\[
W=
\begin{bmatrix}
0.2 & 0.4\\
0.5 & 0.3
\end{bmatrix}
\]

A weight matrix represents connections between layers.

## 3. Dot product

For two vectors:

\[
\mathbf{x}=[x_1,x_2]
\]

\[
\mathbf{w}=[w_1,w_2]
\]

Their dot product is:

\[
\mathbf{x}\cdot\mathbf{w}
=x_1w_1+x_2w_2
\]

Example:

\[
[2,3]\cdot[4,5]
=2(4)+3(5)=23
\]

## 4. Matrix multiplication

Consider:

\[
A=
\begin{bmatrix}
1&2\\
3&4
\end{bmatrix}
\]

\[
B=
\begin{bmatrix}
5&6\\
7&8
\end{bmatrix}
\]

Then:

\[
AB=
\begin{bmatrix}
19&22\\
43&50
\end{bmatrix}
\]

Matrix multiplication allows neural networks to process
many neurons and examples efficiently.

## 5. Dimensions

Suppose a batch contains 32 examples and 10 features.

\[
X\in\mathbb{R}^{32\times10}
\]

Suppose a layer contains 5 neurons.

\[
W\in\mathbb{R}^{10\times5}
\]

Then:

\[
Z=XW
\]

\[
Z\in\mathbb{R}^{32\times5}
\]

The dimensions must be compatible.

## 6. Linear transformation

A neural network layer commonly performs:

\[
Z=XW+b
\]

Where:

- X = input matrix
- W = weight matrix
- b = bias vector
- Z = pre-activation output

An activation function is subsequently applied.

\[
A=f(Z)
\]

## 7. Calculus and derivatives

A derivative measures the rate of change of a function.

For:

\[
f(x)=x^2
\]

The derivative is:

\[
f'(x)=2x
\]

At x = 3:

\[
f'(3)=6
\]

Derivatives help determine how model parameters
affect the loss.

## 8. Partial derivatives

For a function of multiple variables:

\[
f(x,y)=x^2+3y
\]

The partial derivatives are:

\[
\frac{\partial f}{\partial x}=2x
\]

\[
\frac{\partial f}{\partial y}=3
\]

Neural networks use partial derivatives to calculate
gradients for individual parameters.

## 9. Gradient

The gradient is a vector containing partial derivatives.

\[
\nabla L(\theta)=
\begin{bmatrix}
\partial L/\partial\theta_1\\
\partial L/\partial\theta_2
\end{bmatrix}
\]

It describes the direction of steepest increase
in the loss function.

Gradient descent moves in the opposite direction.

## 10. Chain rule

If:

\[
y=f(u), \quad u=g(x)
\]

Then:

\[
\frac{dy}{dx}
=
\frac{dy}{du}\frac{du}{dx}
\]

The chain rule is the mathematical foundation
of backpropagation.

## 11. Probability

For classification, neural networks frequently produce
probabilities.

For a binary outcome:

\[
P(y=1|x)=p
\]

\[
P(y=0|x)=1-p
\]

A probability must be between zero and one.

## 12. Python experiment

```python
import numpy as np

x = np.array([2, 3])
w = np.array([4, 5])

result = np.dot(x, w)

print("Dot product:", result)

matrix_a = np.array([
    [1, 2],
    [3, 4]
])

matrix_b = np.array([
    [5, 6],
    [7, 8]
])

print(matrix_a @ matrix_b)
```

## 13. Practical exercises

1. Calculate a dot product manually.
2. Multiply two 2x2 matrices.
3. Explain matrix dimensions.
4. Differentiate x^3.
5. Calculate a partial derivative.
6. Explain the chain rule.
7. Describe the purpose of a gradient.

## 14. Key takeaway

Linear algebra represents neural network computations.
Calculus explains parameter sensitivity.
Optimization uses these derivatives to improve predictions.