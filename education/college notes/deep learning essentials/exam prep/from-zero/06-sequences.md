# Lesson 6: sequences, memory, and attention

## Watch first, then read this

StatQuest, Recurrent neural networks: https://www.youtube.com/watch?v=AsNTP8Kwu80

StatQuest, LSTM clearly explained: https://www.youtube.com/watch?v=YCzL96nL7j0

Only if attention is still unclear after those two, 3Blue1Brown on attention: https://www.youtube.com/watch?v=eMlx5fFNoYc

## What you need from before

You need the weight, the activation and the layer, and the chain rule as a product of slopes along a path. This lesson applies those ideas to data that arrives one item at a time.

## Why order breaks a normal network

Think of a keyboard that suggests the next letter as you type. You type h, e, l, and it offers l. You type w, o, r, and it offers l again, for a different reason.

Two things about this break the networks from lesson 5. First, the input size is fixed. An image network takes thirty two by thirty two numbers, while a sentence is four characters now and forty next time. Second, the same input means different things at different positions. A **sequence** is data where the order carries information that the values alone do not. The l after he finishes hello. The l after wor finishes world. A plain network sees the input l and cannot know what came before, because it treats every input as independent.

A fixed window of the last three letters fails once you need one from twenty steps back, and needs separate weights per length.

## The recurrent idea

A **recurrent neural network** fixes both problems with one move. It keeps a small vector called the **state**, and a single cell reads the input one item at a time, updating that state as it goes.

$$s_t = \sigma(U x_t + W s_{t-1} + b)$$

Read it one symbol at a time. x_t is the input at step t and s_t is the state after it, while s_{t-1} is the state from the step before. U maps the input into the state, W maps the previous state into the current one, b is a bias, and σ is the sigmoid applied to each element. The term W s_{t-1} is the only one carrying the past forward.

U, W and b never change between steps, so the same small function runs at step one and at step one hundred. That is **parameter sharing**, and it is why length no longer matters.

Worked step, with a state of two numbers and an input of 1 and 0. Input weights 0.4 and 0.1, then minus 0.3 and 0.6. State weights 0.8 and 0.2, then 0.1 and 0.9. Bias 0.1 and minus 0.1. Previous state 0.5 and 0.2.

Input term. First element, 0.4 times 1 plus 0.1 times 0, which is 0.4. Second, minus 0.3 times 1 plus 0.6 times 0, which is minus 0.3.

Recurrent term. First element, 0.8 times 0.5 plus 0.2 times 0.2, which is 0.44. Second, 0.1 times 0.5 plus 0.9 times 0.2, which is 0.23.

Add the bias and apply the sigmoid. First element, 0.4 plus 0.44 plus 0.1 is 0.94, whose sigmoid is 0.719. Second, minus 0.3 plus 0.23 minus 0.1 is minus 0.17, whose sigmoid is 0.458.

The new state is 0.719 and 0.458. At the next step those numbers go back in on the right of W, beside the next input, and that feedback is the architecture. The prediction is a separate map, y_t = O of V s_t plus c, with O turning the result into probabilities.

## Why training a recurrent network is expensive

Training needs a gradient, so you lay the network out flat: ten steps become a chain of ten copies of the same cell. That is **unrolling**, and backpropagation on it is **backpropagation through time**.

Two costs arrive together. All ten copies share one W, so the gradient for W sums ten contributions, each travelling back through every step between it and the loss. And the steps cannot run in parallel, since step four needs the state from step three.

To travel from the loss at step ten back to step one, the chain rule multiplies one slope per step:

$$\frac{\partial s_t}{\partial s_k} = \prod_{j=k}^{t-1} \frac{\partial s_{j+1}}{\partial s_j}$$

Each factor is the sigmoid slope at that step, times W, and that slope is at most 0.25, shown in lesson 3. So a chain of ten steps is at most 0.25 multiplied by itself ten times: 0.25 squared is 0.0625. Four steps is 0.0039. Eight steps is 0.0000153. Ten steps is 0.00000095, which is one over 1,048,576.

That is the **vanishing gradient**. After ten steps the earliest input's pull on the loss has shrunk a million fold, so its weight barely moves and long range dependencies cannot be learned. If the factors sat above one the product would grow without limit, which is the **exploding gradient**, cured by clipping the gradient's length.

The slides state the same bound as γλ to the power t minus k, with γ at most 0.25 for the sigmoid and λ bounding W's size.

## The gated fix

The fix is to stop multiplying the old state by a small number each step. A **gate** is a vector between zero and one, produced by a sigmoid and used to scale another vector element by element, so one lets content through and zero blocks it.

The decisive change is addition. In the plain update the old state is multiplied by W inside a sigmoid, so it is squeezed every step. A **long short term memory** cell adds the old state to the new content instead, and addition has derivative one, so a path built from additions and from gate values near one carries the gradient back unshrunk. That is why a sum does not vanish where a product did.

The cell keeps two vectors. s_t is the **cell state**, the long term store, and h_t is the gated state handed outside.

Three gates in plain words. The **forget gate** f_t decides what to keep of the old cell state. The **input gate** i_t decides how much of the new candidate to write in. The **output gate** o_t decides how much of the cell state to expose.

As the slides write them, with the circled dot an elementwise product:

$$o_t = \sigma(W_o h_{t-1} + U_o x_t + b_o)$$

$$f_t = \sigma(W_f h_{t-1} + U_f x_t + b_f)$$

$$i_t = \sigma(W_i h_{t-1} + U_i x_t + b_i)$$

$$\tilde{s}_t = \sigma(W h_{t-1} + U x_t + b)$$

$$s_t = f_t \odot s_{t-1} + i_t \odot \tilde{s}_t$$

$$h_t = o_t \odot \sigma(s_t)$$

Every symbol. x_t is the input at step t and h_{t-1} the gated state from before. W_f, W_i and W_o act on that state, U_f, U_i and U_o on the input, and b_f, b_i and b_o are the biases. s tilde is the **candidate**, the content proposed for the store, and σ of s_t squashes the cell state into zero to one as it leaves.

Two printing slips. The o_t line prints U with a zero subscript, a typo for U_o, and the last line prints f_t where the diagram needs o_t.

One numeric step. Old cell state 1.4, forget gate 0.9, candidate 0.6, input gate 0.8. Then s_t is 0.9 times 1.4 plus 0.8 times 0.6, which is 1.26 plus 0.48, which is 1.74. Keep ninety percent of what was there, add eighty percent of the new, and the store grows instead of being overwritten.

## The GRU, briefly

The **gated recurrent unit** is the LSTM with two gates. The sheet labels them o_t and i_t. The gate o_t scales the previous state inside the candidate and is usually called the reset gate. The gate i_t weighs the candidate against the retained state, whose share is one minus i_t, so i_t is the update gate. The forget gate is replaced by one minus the update gate, so one number sets both how much to keep and how much to add. The cell therefore holds one state rather than two, and needs two sets of gate weights rather than three, so it has fewer parameters and trains faster. The slides call it the simpler, equally popular variant.

## Attention

An **encoder decoder** model reads the input with one network and writes the output with another. The encoder ends in a single state, the **concept vector**, and the decoder starts from it.

The bottleneck is easy to state. A forty word sentence is squeezed into one fixed vector, and the decoder never looks at the input again. All it knows about word thirty one is whatever survived.

**Attention** removes the bottleneck by letting the decoder look back. At each step it scores every encoder position, turns the scores into weights, and averages the encoder states by those weights.

$$e_{jt} = V_{att}^{T} \tanh(U_{attn} s_{t-1} + W_{attn} h_j)$$

The score e_jt says how relevant position j is to the current decoder step. s_{t-1} is the decoder state, h_j the encoder state at position j, and V_att, U_attn and W_attn are learned matrices. The sheet writes c_j where this line uses h_j, both naming the same state.

Scores are raw numbers, so a **softmax** exponentiates each and divides by the total, with n the number of encoder positions:

$$\alpha_{jt} = \frac{\exp(e_{jt})}{\sum_{j=1}^{n} \exp(e_{jt})}$$

Every weight is positive and they add to one, so they form a distribution over positions, and that distribution is what attention means.

The **context vector** is their weighted sum:

$$c_t = \sum_{j=1}^{n} \alpha_{jt} h_j$$

Three positions, worked. Scores 2, 1 and 0. Exponentiate to 7.389, 2.718 and 1.000, which sum to 11.107. Divide to get 0.665, 0.245 and 0.090. If the encoder states are 1, 0 and minus 1, the context vector is 0.665 times 1, plus 0.245 times 0, plus 0.090 times minus 1, which is 0.575. So the decoder sees a blend of all three, weighted towards the first.

## Check yourself, answers below

1. Why can a plain network not take a sentence of any length?
2. In the state update, which term carries information from earlier steps?
3. Why does the sigmoid slope cap each factor of the gradient product at 0.25?
4. Why does an additive cell update avoid the vanishing gradient that a multiplicative one suffers?
5. Name the three LSTM gates and the decision each one makes.
6. All three attention scores are 0. What are the weights?

Answers.

1. Its input layer holds a fixed number of weights, and it treats each input as independent, so order is invisible.
2. The term W s_{t-1}, with W reused unchanged at every step.
3. The slope is output times one minus output, largest at 0.25 when the output is 0.5.
4. The old state is added rather than multiplied, and addition has derivative one, so the path is not shrunk per step.
5. Forget decides what to keep of the old cell state, input decides what to write from the candidate, output decides how much to expose.
6. One third each, since equal scores exponentiate equally and the softmax divides evenly.
