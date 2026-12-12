# Module 9: Introduction to sequential modelling

## What this module is about

Sequence learning deals with ordered inputs whose length is not fixed and whose successive values are not independent. The module builds a recurrent network for such data, derives backpropagation through time, and shows why the resulting gradients vanish or explode.

## Watch this, one short video

**StatQuest, Recurrent neural networks, clearly explained.** https://www.youtube.com/watch?v=AsNTP8Kwu80

The hidden state carried through time, and why sharing one weight matrix across steps is the whole trick. This makes the BPTT sum over time paths intuitive rather than algebraic.

## Definitions you must be able to state

- **Sequence learning**: learning patterns from data ordered over time, space, or any dimension.
- **Time step**: one position in the input sequence.
- **Recurrent neural network**: a network that carries its state from one step to the next through a recurrent connection, so the output depends on earlier inputs.
- **State**: the vector s_i that records information from all previous steps.
- **Parameter sharing**: using the same U, W, V, b and c at every step.
- **Backpropagation through time**: backpropagation over the unrolled network, summing gradients along every path that reaches a shared parameter.
- **Truncated backpropagation**: restricting the gradient product to fewer than t minus k terms.
- **Vanishing gradient**: the per-step Jacobian product has magnitude below one, so the gradient shrinks towards zero going back.
- **Exploding gradient**: that product exceeds one in magnitude, so the gradient grows exponentially going back.
- **Output types**: a sequence task can be one to one, one to many, many to one, or many to many.

## Formulas

$$
s_i = \sigma(U x_i + W s_{i-1} + b)
$$

$$
y_i = O(V s_i + c)
$$

Here U maps the input to the state, W maps the previous state forward, V maps the state to the output, b and c are biases, σ is the activation, O is the output function, and i is the time step. The slide prints the second line as s_i = O(V s_i + c), which is a typo for y_i. Shapes: x_i in R^n, s_i in R^d, y_i in R^k for k classes, U in R^{n x d}, W in R^{d x d}, V in R^{d x k}.

Total loss and per-step loss:

$$
L(\theta) = \sum_{t=1}^{T} L_t(\theta), \qquad L_t(\theta) = -\log(y_{tc})
$$

where θ is the set U, V, W, b, c, y_tc is the predicted probability of the true character at step t, and T is the number of steps.

Gradient accumulation in BPTT:

$$
\frac{\partial L(\theta)}{\partial W} = \sum_{t=1}^{T} \frac{\partial L_t(\theta)}{\partial W}
$$

$$
\frac{\partial L_t(\theta)}{\partial W} = \frac{\partial L_t(\theta)}{\partial s_t} \sum_{k=1}^{t} \frac{\partial s_t}{\partial s_k} \frac{\partial^{+} s_k}{\partial W}
$$

where the plus sign marks the explicit derivative with the other state inputs held constant, and the sum collects every path from L_t back to W.

Chain rule along the state path:

$$
\frac{\partial s_t}{\partial s_k} = \prod_{j=k}^{t-1} \frac{\partial s_{j+1}}{\partial s_j}
$$

One term of that product, with a_j = W s_{j-1} + b and s_j = σ(a_j):

$$
\frac{\partial s_j}{\partial s_{j-1}} = \mathrm{diag}(\sigma'(a_j))\, W
$$

The bound that decides the whole problem:

$$
\left\| \frac{\partial s_t}{\partial s_k} \right\| \le (\gamma \lambda)^{t-k}
$$

where γ is at most one quarter for the logistic sigmoid and at most one for tanh, because σ' is bounded, and λ bounds the size of W. If γλ is below one the gradient vanishes. If γλ is above one it could explode.

## Worked numbers from the slides

The slides use next character prediction with four characters, d, e, p and the stop token, over four steps. The predicted probabilities are:

| character | t1 | t2 | t3 | t4 |
|---|---|---|---|---|
| d | 0.2 | 0.2 | 0.2 | 0.2 |
| e | 0.6 | 0.6 | 0.1 | 0.1 |
| p | 0.1 | 0.1 | 0.6 | 0.6 |
| stop | 0.1 | 0.1 | 0.1 | 0.1 |

The true characters are e, e, p and stop, so the true rows are one hot. The slides define the loss as minus log of the predicted probability of the true character at each step and stop there, so no numeric total appears.

## Comparisons and traps

| Point | Feedforward or CNN | RNN |
|---|---|---|
| Input size | fixed, such as 32 by 32 images | arbitrary, the same parameters serve 10 or 100 steps |
| Inputs | independent | dependent, the state carries the past |
| Failure | cannot express order | long range information is diluted |

Three traps.

1. Feeding all previous inputs at every step fails, because the function then differs at each step and the network becomes length sensitive.
2. The recursion is in W s_{i-1}, not in V. V touches only the output.
3. BPTT is backpropagation plus a sum over time paths. Drop the sum and you have one step only.

## Ten likely closed-book questions

1. Why do feedforward and convolutional networks fail on sequences?
Answer: The input size is fixed and each input is independent.
Reason: Both break on text, audio and video.

2. What three requirements lead to the RNN?
Answer: Model dependence between inputs, allow a variable number of inputs, use the same function at each step.
Reason: The slides list these three first.

3. Why is feeding all previous inputs infeasible?
Answer: The function differs at every step, so the network becomes length sensitive.
Reason: A length 100 sequence needs f1 through f100.

4. Write the state update and name the recurrent term.
Answer: s_i = σ(U x_i + W s_{i-1} + b), and W s_{i-1} is the recurrent term.
Reason: It is the only term that carries the previous state forward.

5. What does parameter sharing buy?
Answer: The network becomes agnostic to the length of the input.
Reason: The same function runs at every step.

6. What is the total loss in BPTT?
Answer: The sum over steps of minus log of the predicted probability of the true character.
Reason: The slides call it the sum over all time steps.

7. Why does the state derivative become a long product?
Answer: The chain rule multiplies one Jacobian per step between k and t.
Reason: Each state depends on the state before it.

8. When does the gradient vanish?
Answer: When γλ is below one, since the bound decays like γλ to the power t minus k.
Reason: γ is capped at one quarter for logistic and one for tanh.

9. What remedy do the slides give?
Answer: Truncated backpropagation, restricting the product to fewer than t minus k terms.
Reason: It shortens the product that explodes or decays.

10. Name the three limitations of plain RNNs.
Answer: Long term dependencies, vanishing and exploding gradients, slow sequential processing.
Reason: The slide lists exactly these.

## If you only remember five things

1. Sequences break both assumptions of earlier networks, fixed size and independent inputs.
2. An RNN is one shared function applied at every step, with the previous state fed back through W.
3. BPTT sums per-step gradients over all paths from the loss back to the shared parameter.
4. The state derivative is a product of Jacobians bounded by γ times the size of W, so it vanishes or explodes.
5. Truncating the product is the slide's fix, while memory and speed stay open problems.
