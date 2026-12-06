# 08 - NEURAL NETWORK MATHEMATICAL FORMULA SHEET

## 1. Neuron

\[
z=\sum_{i=1}^{n}w_ix_i+b
\]

\[
a=f(z)
\]

## 2. Linear layer

\[
Z=XW+b
\]

\[
A=f(Z)
\]

## 3. Sigmoid

\[
\sigma(x)=\frac{1}{1+e^{-x}}
\]

\[
\sigma'(x)=\sigma(x)(1-\sigma(x))
\]

## 4. Tanh

\[
\tanh(x)=\frac{e^x-e^{-x}}{e^x+e^{-x}}
\]

\[
\tanh'(x)=1-\tanh^2(x)
\]

## 5. ReLU

\[
ReLU(x)=\max(0,x)
\]

## 6. Leaky ReLU

\[
f(x)=\max(\alpha x,x)
\]

## 7. Softmax

\[
p_i=\frac{e^{z_i}}{\sum_j e^{z_j}}
\]

## 8. Mean squared error

\[
MSE=\frac1n\sum_{i=1}^{n}(\hat y_i-y_i)^2
\]

## 9. Mean absolute error

\[
MAE=\frac1n\sum_{i=1}^{n}|\hat y_i-y_i|
\]

## 10. Binary cross-entropy

\[
BCE=-[y\log(p)+(1-y)\log(1-p)]
\]

## 11. Categorical cross-entropy

\[
CE=-\sum_i y_i\log(p_i)
\]

## 12. Gradient descent

\[
\theta_{t+1}=\theta_t-\eta\nabla L(\theta_t)
\]

## 13. Chain rule

\[
\frac{dy}{dx}
=
\frac{dy}{du}\frac{du}{dx}
\]

## 14. Attention

\[
Attention(Q,K,V)=
Softmax\left(\frac{QK^T}{\sqrt{d_k}}\right)V
\]

## 15. Convolution output size

For a one-dimensional convolution:

\[
Output=
\left\lfloor
\frac{N+2P-D(K-1)-1}{S}+1
\right\rfloor
\]

Where:
- N = input size.
- P = padding.
- D = dilation.
- K = kernel size.
- S = stride.

## 16. Parameter count for dense layer

\[
Parameters=(n_{in}\times n_{out})+n_{out}
\]

The second term represents biases.

## 17. Training batch count

For dataset size N and batch size B:

\[
Batches=\left\lceil\frac{N}{B}\right\rceil
\]

## 18. Important numerical principles

- Avoid division by zero.
- Use stable softmax calculations.
- Watch for exploding values.
- Watch for vanishing gradients.
- Check tensor dimensions.
- Normalize features where appropriate.
- Verify gradient calculations.

## 19. Formula revision checklist

- [ ] Weighted sum.
- [ ] Matrix multiplication.
- [ ] Sigmoid derivative.
- [ ] ReLU.
- [ ] Softmax.
- [ ] MSE.
- [ ] Cross-entropy.
- [ ] Chain rule.
- [ ] Gradient descent.
- [ ] Attention.