# Module 5: Neural network optimization

## What this module is about

The module explains how weights and biases are adjusted to reduce a loss, and why plain gradient descent is not enough. It covers the bias variance trade-off, five regularisation methods, and the activation functions with their derivatives.

## Watch this, one short video

**StatQuest, Stochastic gradient descent, clearly explained.** https://www.youtube.com/watch?v=vMh0zPT0tLI

The clean statement of why one example per update behaves differently from the whole set.

**ByteQuest, Adam optimisation explained visually.** https://www.youtube.com/watch?v=MWZakqZDgfQ

Two moments, bias correction, and the update. Worth ten minutes because Adam is the commonest multiple-correct option in this module.

**Optional, StatQuest, Ridge regression.** https://www.youtube.com/watch?v=Q81RR3yKn30

Only for the L2 penalty picture. Note that the deck never covers L1, and that dropout and the bias variance split are not covered well by any video here, so the sheet is the better source for those.

## Definitions you must be able to state
- **Iteration**: one parameter update from one batch.
- **Batch size**: the examples in one pass before an update.
- **Epoch**: one complete pass through the training set.
- **Learning rate**: the hyperparameter setting the step size.
- **Batch gradient descent**: sums the error over all examples, updating once per epoch.
- **Stochastic gradient descent**: updates from one example per iteration.
- **Mini-batch gradient descent**: updates from a small batch, midway between them.
- **Momentum**: adds a moving average of past updates to the gradient.
- **Adagrad**: gives each weight its own rate, scaled by its summed squared gradients.
- **RMSProp**: gives each weight its own rate, scaled by a moving average of squared gradients.
- **Adam**: combines momentum and RMSProp.
- **Bias**: the gap between the expected prediction and the true function.
- **Variance**: the squared spread of predictions across training samples.
- **Regularization**: penalties that push the model toward simpler patterns.
- **Dropout**: temporarily removing a node and its connections in training.

## Formulas

Gradient descent:

$$w_{t+1} = w_t - \eta \nabla L(w_t)$$

$w_t$ is the weight, $\eta$ the rate, $\nabla L(w_t)$ the loss gradient.

Momentum, accumulated update form:

$$\text{update}_t = \gamma\,\text{update}_{t-1} + \eta \nabla L(w_t), \qquad w_{t+1} = w_t - \text{update}_t$$

$\gamma$ is the momentum term and $\text{update}_{t-1}$ the running update, starting at zero.

Momentum, moving average form:

$$m_t = \beta m_{t-1} + (1-\beta)\frac{\partial L}{\partial w_t}, \qquad w_{t+1} = w_t - \alpha m_t$$

$m_t$ aggregates gradients at time $t$ and starts at zero, $\beta$ is the averaging parameter near 0.9, $\alpha$ is the rate, $\partial L/\partial w_t$ the derivative.

Adagrad:

$$\eta'_t = \frac{\eta}{\sqrt{\alpha_t + \epsilon}}, \qquad \alpha_t = \sum_{i=1}^{t} g_i^2, \qquad w_t = w_{t-1} - \eta'_t \frac{\partial L}{\partial w_{t-1}}$$

$\eta$ is the base rate, 0.01 in the deck, $\alpha_t$ the sum of squared gradients, $g_i$ the gradient at step $i$, $\epsilon$ a small constant.

RMSProp:

$$v_t = \beta v_{t-1} + (1-\beta)\left(\frac{\partial L}{\partial w_t}\right)^2, \qquad w_{t+1} = w_t - \frac{\alpha_t}{\sqrt{v_t + \epsilon}}\frac{\partial L}{\partial w_t}$$

$v_t$ is the moving average of squared gradients, starting at zero, $\beta$ is 0.9, $\alpha_t$ the rate at time $t$, $\epsilon$ is $10^{-8}$.

Adam:

$$m_t = \beta_1 m_{t-1} + (1-\beta_1)\frac{\partial L}{\partial w_t}, \qquad v_t = \beta_2 v_{t-1} + (1-\beta_2)\left(\frac{\partial L}{\partial w_t}\right)^2$$

$$\hat{m}_t = \frac{m_t}{1-\beta_2^{\,t}}, \qquad \hat{v}_t = \frac{v_t}{1-\beta_2^{\,t}}, \qquad w_{t+1} = w_t - \alpha\frac{\hat{m}_t}{\sqrt{\hat{v}_t} + \epsilon}$$

$\beta_1$ is the first moment decay at 0.9, $\beta_2$ the second at 0.999, $\alpha$ the step size at 0.001, $\epsilon$ stops division by zero. The deck prints $1-\beta_2$ throughout.

L2 regularised loss:

$$\hat{L}(w) = L(w) + \lambda\|w\|^2$$

$L(w)$ is the loss, $\lambda$ the penalty term, $\lambda\|w\|^2$ the regularisation term.

Bias and variance:

$$\text{Bias}[\hat{f}(x)] = E[\hat{f}(x)] - f(x), \qquad \text{Var}[\hat{f}(x)] = E\left[(\hat{f}(x) - E[\hat{f}(x)])^2\right]$$

$f(x)$ is the true model, $\hat{f}(x)$ the fitted model, $E$ the expectation over samples.

## Worked numbers from the slides

- 1000 images at batch size 100 gives 10 batches, so an epoch is 10 iterations and 10 updates.
- The curve demo samples 25 of 100 points, k times, for degree 1 and degree 9 models.
- Momentum takes $\gamma$ of 0.9, with unrolled updates $\eta\nabla L(w_1)$, then $\gamma\eta\nabla L(w_1)+\eta\nabla L(w_2)$, then $\gamma^2\eta\nabla L(w_1)+\gamma\eta\nabla L(w_2)+\eta\nabla L(w_3)$.
- Adam defaults: $\alpha=0.001$, $\beta_1=0.9$, $\beta_2=0.999$, $\epsilon=10\text{E-}8$.
- Dropout at 50 percent turns a training weight of 1 into 0.5 at test.

## Comparisons and traps

| Method | Update uses | Behaviour and trap |
|---|---|---|
| Batch descent | Whole set, one update per epoch | Slow and memory heavy |
| SGD | One example | Fast but noisy, an approximate gradient |
| Mini-batch | A small batch | Faster than batch, less noisy than SGD |
| Momentum | Past updates plus current gradient | Escapes slopes but oscillates and overshoots |
| Adagrad | Summed squared gradients per weight | The rate keeps decaying as the sum grows |
| RMSProp | Moving average of squared gradients | Fixes the decaying rate of Adagrad |
| Adam | Two moments with bias correction | Momentum plus RMSProp, two decay rates |

| Function | Formula | Range | Derivative |
|---|---|---|---|
| Sigmoid | $1/(1+e^{-x})$ | 0 to 1 | $g(z)(1-g(z))$ |
| Tanh | $(e^{x}-e^{-x})/(e^{x}+e^{-x})$ | -1 to 1 | $1-(g(z))^2$ |
| ReLU | $\max(0,x)$ | 0 upward | 1 for $z>0$, 0 for $z<0$, 0 or 1 at $z=0$ |
| Leaky ReLU | $\max(\alpha z, x)$, small $\alpha$ | negative slope below zero | 1 for $z>0$, $\alpha$ for $z<0$, $\alpha$ at $z=0$ |

Traps. The deck lists L2 only, so claim no L1 slide. Tanh beats sigmoid because it is zero centred. ReLU has no derivative at zero, so the deck takes a subgradient.

## Ten likely closed-book questions

1. Difference between an iteration and an epoch?
Answer: an iteration is one batch update, an epoch is one full pass. Reason: terminology slides.
2. Why is a very small learning rate harmful?
Answer: tiny steps, slow convergence, and it sticks in local minima. Reason: slide 13.
3. Why does momentum help on gentle slopes?
Answer: accumulated history keeps the step large when the gradient is small. Reason: slide 29.
4. What limits momentum?
Answer: oscillations and overshooting the objective. Reason: slide 29.
5. How does Adagrad give each weight its own rate?
Answer: it divides the base rate by the root of its summed squared gradients. Reason: slide 31.
6. What does RMSProp change?
Answer: it uses a moving average of squared gradients. Reason: slide 33.
7. Which algorithms does Adam combine?
Answer: momentum and RMSProp. Reason: slide 36.
8. State the bias and variance formulas.
Answer: bias is $E[\hat{f}(x)]-f(x)$, variance is $E[(\hat{f}(x)-E[\hat{f}(x)])^2]$. Reason: slides 51 and 52.
9. Why scale by $1/(1-p)$ in dropout training?
Answer: to keep the expected activation sum unchanged. Reason: slide 82.
10. Derivatives of sigmoid and tanh?
Answer: $g(z)(1-g(z))$ and $1-(g(z))^2$. Reason: slides 100 to 102.

## If you only remember five things

1. Every optimizer refines one step along the scaled gradient.
2. Momentum and Adam use history, Adagrad and RMSProp rescale rates.
3. High bias underfits, high variance overfits, both feed the mean square error, and the sweet spot lies between.
4. Regularisation covers L2, augmentation, early stopping, ensembles, dropout.
5. ReLU is the default activation because it is cheap and fast.
