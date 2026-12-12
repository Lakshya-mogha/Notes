# Module 4: Backpropagation

## What this module is about

Backpropagation computes the loss gradient for every weight and bias by carrying the error backwards through the chain rule. It runs on a two input, two hidden, two output network from inputs 0.05 and 0.10 to updated weights.

## Watch this first, ten minutes

3Blue1Brown, Backpropagation calculus, https://www.youtube.com/watch?v=tIeHLnjs5U8

Watch it once at 1.5 speed before you read the formulas below. It animates why a hidden unit's error is a sum over every path to the loss, which is the one step that the slides state but never show.

Then open `backprop-walkthrough.html` in this same folder. Ten steps, the slide's own numbers, one click at a time.

More videos, and the rule for how much video to watch at all, are in `videos.md`.

## Definitions you must be able to state
- **Backpropagation**: the procedure that repeatedly adjusts weights to minimise the gap between actual and desired outputs.
- **Forward pass**: the layer by layer computation of nets, activations and prediction.
- **Pre-activation**: the net value at a unit, the weighted sum below plus its bias.
- **Post-activation**: the out value at a unit, its activation applied to its net value.
- **Total error**: the halved sum of the squared errors of all output units.
- **Delta**: the derivative of the total error with respect to a net.
- **Chain rule along multiple paths**: the rule that a quantity reaching the loss by several routes sums its derivative over those routes.

## Formulas

Sigmoid derivative:

$$ \frac{\partial a}{\partial z} = a\left(1-a\right) $$

Here a is the post-activation. It comes from differentiating one over one plus e to the power minus z.

Forward pass:

$$ net_{h1} = w_1 i_1 + w_3 i_2 + b_1, \qquad out_{h1} = \frac{1}{1+e^{-net_{h1}}} $$

Here the net is the weighted sum plus bias and the out is its sigmoid.

Total error:

$$ E_{total} = \frac{1}{2}\sum_{i=1}^{2}\left(target_i - output_i\right)^{2} = E_{o1} + E_{o2} $$

Here the sum runs over both output units and the half cancels a factor of two.

Output layer delta, with its chain rule step:

$$ \frac{\partial E_{total}}{\partial net_{o1}} = \frac{\partial E_{total}}{\partial out_{o1}} \cdot \frac{\partial out_{o1}}{\partial net_{o1}} = -\left(target_{o1}-out_{o1}\right) \cdot out_{o1}\left(1-out_{o1}\right) $$

Here the first factor is minus the residual, the second the slope.

Output layer weight gradient, with its chain rule step:

$$ \frac{\partial E_{total}}{\partial w_5} = \frac{\partial E_{total}}{\partial out_{o1}} \cdot \frac{\partial out_{o1}}{\partial net_{o1}} \cdot \frac{\partial net_{o1}}{\partial w_5} = \delta_{o1} \cdot out_{h1} $$

Here the last factor is the hidden output the weight multiplies.

Hidden layer delta, summed over both paths:

$$ \frac{\partial E_{total}}{\partial out_{h1}} = \frac{\partial E_{o1}}{\partial out_{h1}} + \frac{\partial E_{o2}}{\partial out_{h1}} = \delta_{o1} w_5 + \delta_{o2} w_6 $$

Here each path contributes a downstream delta times its weight.

Hidden layer weight gradient, with its chain rule step:

$$ \frac{\partial E_{total}}{\partial w_1} = \frac{\partial E_{total}}{\partial out_{h1}} \cdot \frac{\partial out_{h1}}{\partial net_{h1}} \cdot \frac{\partial net_{h1}}{\partial w_1} $$

Here the middle factor is the slope, the last the input 0.05.

Parameter update rule:

$$ w_{new} = w - \eta \frac{\partial E_{total}}{\partial w} $$

Here eta is the learning rate and the second term is the gradient.

Softmax with cross entropy, output layer:

$$ \nabla_{a_L} L(\theta) = -\left(e(l) - \hat{y}\right), \qquad \frac{\partial L(\theta)}{\partial a_{Li}} = -\left(1_{l=i} - \hat{y}_i\right) $$

Here e of l is one at the true class. The quotient rule collapses the softmax ratio to y hat sub l times one minus y hat sub l, cancelling the one over y hat sub l.

Hidden units and parameters:

$$ \frac{\partial L(\theta)}{\partial h_{ij}} = \left(W_{i+1,\cdot,j}\right)^{T} \nabla_{a_{i+1}} L(\theta), \qquad \nabla_{a_i} L(\theta) = \nabla_{h_i} L(\theta) \odot \left[\dots, g'(a_{ij}), \dots\right] $$

Here the hidden gradient uses the transposed j th column of the next matrix, and the circled dot is element wise.

$$ \nabla_{W_k} L(\theta) = \nabla_{a_k} L(\theta) \, h_{k-1}^{T}, \qquad \nabla_{b_k} L(\theta) = \nabla_{a_k} L(\theta) $$

Here the weight gradient multiplies the layer delta by the layer below, and the bias gradient is the delta.

## Worked numbers from the slides

Weights are w1 0.15, w2 0.25, w3 0.20, w4 0.35, w5 0.40, w6 0.45, w7 0.50 and w8 0.55. Biases are b1 0.35 and b2 0.60. Inputs are 0.05 and 0.10. Targets are 0.01 and 0.99.

Hidden layer. net h1 equals 0.15 times 0.05 plus 0.20 times 0.10 plus 0.35 times 1, giving 0.3775. out h1 is the sigmoid of 0.3775, giving 0.5933. Likewise net h2 equals 0.3975 and out h2 equals 0.5981.

Output layer. net o1 equals 0.40 times 0.5933 plus 0.50 times 0.5981 plus 0.60 times 1, giving 1.1364. out o1 is the sigmoid of 1.1364, giving 0.7570. Likewise net o2 equals 1.1959 and out o2 equals 0.7678.

Error. E o1 equals one half times the square of 0.01 minus 0.756959, giving 0.2790. E o2 equals one half times the square of 0.99 minus 0.7677, giving 0.0247. E total equals 0.3037.

Gradient for w5. The derivative with respect to out o1 is minus 0.01 minus 0.756959, giving 0.7470. The sigmoid slope is 0.7570 times 1 minus 0.7570, giving 0.1839. The derivative of net o1 with respect to w5 is out h1, giving 0.5933. The three multiply to 0.0815, and 0.40 minus 0.5 times 0.0815 gives 0.3592.

The same route gives w6 new 0.4617, w7 new 0.4589 and w8 new 0.5618. For the bias, 0.7470 times 0.1839 times 1 gives 0.1374, and 0.6 minus 0.5 times 0.1374 gives 0.5313. For the second bias, minus 0.2222 times 0.1782 gives minus 0.0395, and 0.6 minus 0.5 times minus 0.0395 gives 0.6197.

Hidden layer, for w1. The error reaches out h1 two ways. The w5 path is 0.7470 times 0.1839 times 0.40, giving 0.05496. The w6 path is minus 0.2222 times 0.1783 times 0.45, giving minus 0.01782. The paths sum to 0.0371. The slope at h1 is 0.5933 times 1 minus 0.5933, giving 0.2413. The derivative of net h1 with respect to w1 is 0.05. The product 0.0371 times 0.2413 times 0.05 is 0.00045, and 0.15 minus 0.5 times 0.00045 is 0.1497.

The remaining hidden parameters are w2 new 0.2497, w3 new 0.1995, w4 new 0.3420, b11 new 0.3434 and b12 new 0.3526. New values apply only to the next pass, where the error reaches 0.291027924, then 0.0000351085.

## Comparisons and traps

| Quantity | Output layer | Hidden layer |
|---|---|---|
| Delta built from | residual times slope | sum of both downstream paths |
| Extra factor | hidden output below it | input below it |

The starting error is printed as 0.298371109 on the overview slide and 0.3037 on the error slide. Quote 0.3037.

The w1 gradient appears as 0.00045 and 0.00043, the o2 slope as 0.1782 and 0.1783.

One slide writes net o1 with w6 where the arithmetic needs w7, and one pseudocode line labelled with the weight matrix computes the hidden gradient.

## Ten likely closed-book questions

1. Compute net h1 for inputs 0.05 and 0.10, w1 0.15, w3 0.20, b1 0.35.
Answer: 0.3775. Reason: 0.0075 plus 0.02 plus 0.35.
2. Compute E total for out o1 0.756959 against 0.01, out o2 0.7677 against 0.99.
Answer: 0.3037. Reason: 0.2790 plus 0.0247.
3. Compute the w5 gradient.
Answer: 0.0815. Reason: 0.7470 times 0.1839 times 0.5933.
4. Compute w5 new with eta 0.5.
Answer: 0.3592. Reason: 0.40 minus 0.5 times 0.0815.
5. State the output delta and its chain rule.
Answer: minus residual times sigmoid slope. Reason: error to output, then output to net.
6. Why does the hidden delta sum two terms?
Answer: the hidden output feeds both output units. Reason: the chain rule adds every route.
7. Why is the slope a times one minus a?
Answer: the derivative reduces to that form. Reason: it saves recomputing the exponential.
8. What is the loss gradient at the last pre-activation under softmax?
Answer: y hat minus the one hot target. Reason: the softmax and log derivatives cancel.
9. Why hold new weights until the next pass?
Answer: every gradient must use the same weights. Reason: mid pass overwrites would mix parameters.
10. Write the update rule.
Answer: w new equals w minus eta times the error gradient. Reason: eta is the learning rate.

## If you only remember five things

1. The sigmoid slope is the output times one minus the output, free from the forward pass.
2. The output delta is minus the residual times that slope, and the weight gradient multiplies it by the input below.
3. A hidden delta sums one downstream delta times one weight for every path to the loss.
4. Each weight becomes the old weight minus the learning rate times its gradient, after all gradients are computed.
5. On the worked net the error is 0.3037, the w5 gradient 0.0815, and w5 moves from 0.40 to 0.3592.
