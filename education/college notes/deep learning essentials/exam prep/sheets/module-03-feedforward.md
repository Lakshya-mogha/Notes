# Module 3: Feed forward neural networks

## What this module is about

Gradient descent replaces guesswork on the error surface with a rule that steps against the gradient, derived here first for a single sigmoid neuron. The module then stacks neurons into a feed forward network, writes the gradient for every weight and bias, and ends with the loss function for each output type.

## Watch this, one short video

**3Blue1Brown, Gradient descent, how neural networks learn.** https://www.youtube.com/watch?v=IHZwWFHWa-w

Why the update is minus the gradient, shown on an animated loss surface. This is also the right preparation for module 5, where every optimiser is a modification of this one step.

**StatQuest, Gradient descent step by step.** https://www.youtube.com/watch?v=sDv4f4s2SB8

The arithmetic version. Closer to what a numerical question wants, so use this one if the geometry already makes sense.

## Definitions you must be able to state
- **Error surface**: the plot of the loss over a range of parameter values, readable by eye only for two parameters.
- **Gradient descent**: a rule that repeatedly adds a small step along the negative gradient so the loss falls.
- **Learning rate**: the small positive constant eta that scales that step.
- **Pre-activation**: the value a at layer i, equal to W times the layer below plus b, before the nonlinearity.
- **Activation function**: the function g that turns the pre-activation into the post-activation, for example sigmoid, tanh or linear.
- **Output activation**: the function O applied at the last layer, for example softmax or linear.
- **Feed forward neural network**: a network whose connections form no cycles, so data flows only from input to output.
- **Loss function**: a function of the parameters that measures how far predictions sit from targets.
- **Softmax**: the output function that turns the last pre-activation into a distribution over the classes.
- **Cross entropy**: the loss that measures the gap between the target and predicted distributions.

## Formulas

Taylor expansion, used to justify the step:

$$ L(\theta + \eta u) = L(\theta) + \eta u^{T} \nabla_\theta L(\theta) + \frac{\eta^{2}}{2!} u^{T} \nabla^{2}_\theta L(\theta) u + \cdots $$

Here theta is the parameter vector, u is the direction, and eta is the learning rate. The terms in eta squared and above vanish for small eta, so the change in loss is eta times the dot product and must be negative.

$$ -1 \le \cos\beta = \frac{u^{T} \nabla_\theta L(\theta)}{\lVert u \rVert \, \lVert \nabla_\theta L(\theta) \rVert} \le 1 $$

Here beta is the angle between the direction and the gradient, so the loss falls most at 180 degrees.

$$ w_{t+1} = w_t - \eta \nabla_{w_t}, \qquad b_{t+1} = b_t - \eta \nabla_{b_t} $$

Here the gradients are partial derivatives of the loss at the current iterate.

$$ \frac{\partial}{\partial w}\frac{1}{1+e^{-(wx+b)}} = \frac{-1}{\left(1+e^{-(wx+b)}\right)^{2}} \cdot e^{-(wx+b)} \cdot (-x) = f(x)\left(1-f(x)\right) \cdot x $$

Here f of x is the sigmoid output, the squared denominator comes from the reciprocal, and x comes from the exponent.

$$ \nabla_w = 2\left(f(x)-y\right) f(x)\left(1-f(x)\right) x, \qquad \nabla_b = 2\left(f(x)-y\right) f(x)\left(1-f(x)\right) $$

Here the residual comes first, the sigmoid slope next, and only the weight gradient carries the input.

$$ \nabla_w = \frac{2}{N}\sum_{i=1}^{N}\left(f(x_i)-y_i\right) f(x_i)\left(1-f(x_i)\right) x_i, \qquad \nabla_b = \frac{2}{N}\sum_{i=1}^{N}\left(f(x_i)-y_i\right) f(x_i)\left(1-f(x_i)\right) $$

Here the sum runs over the points and two over N comes from the averaged squared error.

$$ a_i = W_i h_{i-1} + b_i, \qquad h_i = g(a_i), \qquad f(x) = h_L = O(a_L) $$

Here W sub i and b sub i sit between layer i minus one and layer i, g is the hidden activation and O is the output activation.

$$ \theta = \left[W_1, \dots, W_L, b_1, \dots, b_L\right]^{T} $$

Here the first weight matrices are n by n, the last is k by n, and the biases match.

$$ L(\theta) = \frac{1}{N}\sum_{i=1}^{N}\sum_{j=1}^{k}\left(\hat{y}_{ij}-y_{ij}\right)^{2} $$

Here N is the number of points and k is the number of outputs.

$$ \hat{y}_j = O(a_L)_j = \frac{e^{a_{L,j}}}{\sum_{i=1}^{k} e^{a_{L,i}}} $$

Here the numerator exponentiates one class score and the denominator normalises over all k.

$$ L(\theta) = -\sum_{c=1}^{k} y_c \log \hat{y}_c = -\log \hat{y}_l $$

Here the sum collapses to the true class term when the target is one hot.

## Worked numbers from the slides

This module has no numeric example, so here is the printed symbolic chain and the constants it fixes. Initialisation sets t to 0 and max iterations to 1000, and the loop runs while t stays below that.

The derivative is printed in five steps. Differentiating the reciprocal gives minus one over the squared denominator, the inner derivative leaves minus x, the signs cancel, and the fractions collapse to f of x times one minus f of x.

The assembled gradient is two times residual times slope times x for the weight, and the same without x for the bias.

For two points the gradient is the plain sum from i equal to 1 to 2, and for N points it carries two over N, so N equal to fifty gives 0.04. The other fixed numbers are 1000 iterations and a plotting window from minus 6 to plus 6, which is why brute force fails even with two parameters.

## Comparisons and traps

| Output type | Output activation | Loss function |
|---|---|---|
| Real values | Linear | Squared error |
| Probabilities | Softmax | Cross entropy |

The printed derivative block ends with f of x times one minus f of x, but the line above carries an x and the assembled gradient carries x again. Never copy the last line alone into a weight gradient.

The two point sum is printed without the factor two, while the N point sum carries two over N. Add the scaling yourself when you generalise.

The logistic output is rejected for real targets because it confines the output between 0 and 1. The range is the objection, not the loss. Softmax with cross entropy is the pair carried into backpropagation.

## Ten likely closed-book questions

1. With f of x equal to 0.8, y equal to 0.2 and x equal to 0.5, compute the weight gradient for one point.
Answer: 2 times 0.6 times 0.8 times 0.2 times 0.5 equals 0.096. Reason: residual, slope and input multiply in that order.
2. With N equal to 50 points, what constant scales the summed gradient?
Answer: 0.04. Reason: the factor is two over N.
3. With a one hot target and predicted probability 0.9 on the true class, what is the cross entropy loss?
Answer: minus log of 0.9, which is 0.105. Reason: only the true class term survives.
4. Why is the best step at 180 degrees to the gradient?
Answer: the cosine reaches minus one there, making the dot product as negative as possible. Reason: the loss change is eta times the dot product.
5. State the update rule and name every symbol.
Answer: w at t plus one equals w at t minus eta times its gradient, and the same for b. Reason: the step is against the gradient.
6. What separates a pre-activation from a post-activation?
Answer: the pre-activation is the linear combination, the post-activation applies g. Reason: g supplies the nonlinearity.
7. Why is a logistic output wrong for a rating target such as 7.5?
Answer: it confines the output between 0 and 1. Reason: real targets need a linear output.
8. Why does the loss depend on all parameters?
Answer: the prediction composes every weight and bias. Reason: the composition passes dependence through all layers.
9. When should softmax with cross entropy replace linear with squared error?
Answer: when the target is a probability distribution over classes. Reason: prediction and loss both live on the simplex.
10. After writing the loop for the whole network, which two questions remain?
Answer: how to choose the loss and how to compute the gradient. Reason: module 4 answers the second.

## If you only remember five things

1. Gradient descent steps against the gradient because that lowers the loss fastest for a small step.
2. The sigmoid slope is f of x times one minus f of x, and the weight gradient carries one extra factor of the input.
3. The N point gradient is the summed per point gradient scaled by two over N.
4. A feed forward network stacks pre-activations and activations with no cycles, and its gradient lists every weight and bias.
5. Linear with squared error serves real targets, softmax with cross entropy serves class probabilities.
