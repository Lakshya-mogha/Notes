# Module 2: Foundation of Neural Networks

## What this module is about

It starts from the McCulloch-Pitts neuron, which sums binary inputs and compares the sum to a fixed threshold. It adds learnable weights to get the perceptron, proves convergence, covers non linearly separable functions with a layer of perceptrons, and ends with the sigmoid neuron and the limits of guesswork.

## Watch this, one short video

**StatQuest, The essential main ideas of neural networks.** https://www.youtube.com/watch?v=CqOfi41LfDw

The perceptron as a line, weights as direction, and the step function. This is the module's core picture and it is faster than reading the proof.

**Optional, the McCulloch-Pitts neuron model.** https://www.youtube.com/watch?v=vsV95EDHyu8

Lecture style and dry, but it is the clearest walkthrough of the MP threshold logic, which the slides state once and move on from.

## Definitions you must be able to state
- **McCulloch-Pitts neuron**: a simplified mathematical model of a biological neuron that sums binary inputs and outputs 1 when the sum reaches the threshold.
- **Aggregation**: the function g sums the inputs and the function f takes the decision on that sum.
- **Threshold**: the value θ the sum must reach for the output to be 1.
- **Perceptron**: the simplest artificial neural network, from Frank Rosenblatt in 1958, a binary classifier with a linear decision boundary.
- **Bias**: the weight w0 equal to minus θ, paired with the constant input x0 equal to 1.
- **Linearly separable**: sets P and N are absolutely linearly separable when n plus 1 real numbers exist so that every point of P has weighted sum at least w0 and every point of N falls below w0.
- **Decision boundary**: the line where the weighted sum is zero, dividing the input space into two halves.
- **Hidden layer**: the middle layer of perceptrons between the input and output layers.
- **Multilayer perceptron**: a network with an input layer, an output layer and one or more hidden layers.
- **Sigmoid neuron**: a neuron whose output is the logistic function, a real value between 0 and 1 read as a probability.
- **Error surface**: the plot of the loss over ranges of the parameters.

## Formulas

$$g(x)=\sum_{i=1}^{n} x_i, \qquad y = 1 \text{ if } g(x) \ge \theta, \quad 0 \text{ otherwise}$$

n is the number of inputs, xi one binary input, g their sum and θ the threshold.

$$y = 1 \text{ if } \sum_{i=0}^{n} w_i x_i \ge 0, \quad 0 \text{ otherwise}$$

wi is the weight of input xi, x0 is fixed at 1 and w0 equals minus θ.

$$\cos\alpha = \frac{w^T x}{\lVert w\rVert\,\lVert x\rVert}$$

alpha is the angle between the weight vector and an input vector, zero on the boundary.

$$\cos\alpha_{new} \propto w^T x + x^T x$$

The correction w plus x raises the cosine by the positive term x transpose x.

$$y = \frac{1}{1+\exp\left(-(w_0 + \sum_{i=1}^{n} w_i x_i)\right)} = \frac{1}{1+e^{-w^T x}}$$

w0 is the bias, wi the weight of xi, and the exponent is the negated weighted sum.

$$L(w,b) = \frac{1}{N}\sum_{i=1}^{N}\left(y_i - f(x_i)\right)^2$$

N is the number of samples, yi the target, f of xi the prediction, w and b the parameters.

$$\cos\beta \ge \frac{w^* \cdot w_0 + k\delta}{\sqrt{\lVert w_0\rVert^2 + k}}$$

w* is the unknown solution, w0 the initial weights, k the number of corrections, δ the smallest dot product of w* with a training point.

## Worked numbers from the slides

OR gives w0 below 0, w2 at least minus w0, w1 at least minus w0, and w1 plus w2 at least minus w0. One solution is −1, 1.1, 1.1 for w0, w1, w2, giving the line −1 + 1.1x1 + 1.1x2 = 0. At input 1, 0 the sum is 0.1, so the output is 1.

XOR wants w1 plus w2 below minus w0, contradicting both w1 and w2 being at least minus w0, so no single perceptron solves it.

Four hidden units with bias −2, True +1 and False −1: h1 fires on −1,−1, h2 on −1,+1, h3 on +1,−1, h4 on +1,+1. XOR then needs w1 below w0, w2 at least w0, w3 at least w0, w4 below w0. Three inputs need 8 units and bias −3.

Sigmoid: fit x 0.5 to 0.2, x 2.5 to 0.9. At w 0.30 and b 0.30, f of 2.5 is 0.7408 and f of 0.5 is 0.6106. The loss is 0.5 times 0.9 minus 0.7408 squared plus 0.2 minus 0.6106 squared, that is 0.09697, while the slide table prints 0.09699. The table then lists 0.04131 at 0.75 and −0.50, 0.00753 at 1.80 and −3.00, 0.00736 at 1.20 and −1.50, 0.00065 at 2.00 and −2.60, and 0.00000 at 1.78 and −2.27.

## Comparisons and traps

| Name | Key idea | The one fact most likely to be asked |
| --- | --- | --- |
| McCulloch-Pitts neuron | Sum of binary inputs against a fixed threshold | No weights, fixed threshold, binary inputs |
| Perceptron | Same shape with learnable weights and bias | Real inputs, learnable threshold, still only linearly separable |
| Sigmoid neuron | Logistic output instead of a step | Smooth, continuous, differentiable, output between 0 and 1 |

The jump at the threshold belongs to the perceptron, not the weights, and a sigmoid never outputs exactly 0 or 1.

## Ten likely closed-book questions
1. State the output rule of a McCulloch-Pitts neuron. Answer: 1 when the input sum reaches θ, else 0.
2. What does a perceptron add to the MP neuron? Answer: learnable weights, learnable threshold, real inputs.
3. Why is w0 equal to minus θ called the bias? Answer: with x0 at 1 it shifts the boundary, so θ becomes a weight.
4. Why can one perceptron not compute XOR? Answer: the four inequalities contradict each other.
5. State the perceptron update rules. Answer: w plus x for a positive point below zero, w minus x for a negative point at least zero.
6. Why does adding x to w reduce the angle? Answer: the dot product gains x transpose x.
7. What bounds the correction count in the proof? Answer: the cosine rises with k but cannot exceed 1, so k is finite.
8. How many hidden perceptrons represent any Boolean function of n inputs? Answer: 2 to the n, sufficient but not necessary.
9. Which is false: the sigmoid is continuous, differentiable, or a step function? Answer: the step claim.
10. Why is guesswork hopeless? Answer: searching all parameters is intractable and the plot covered a small range.

## If you only remember five things
1. The MP neuron sums binary inputs and thresholds, with no weights and no learning.
2. The perceptron makes weights and threshold learnable, and its boundary stays linear.
3. The rule moves w toward positive points and away from negative ones, and the angle argument proves finite convergence.
4. A hidden layer of 2 to the n perceptrons represents any Boolean function, so depth buys non linearity.
5. A sigmoid is smooth and differentiable, but its weights need gradient descent, not guessing.