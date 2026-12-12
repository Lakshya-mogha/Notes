# Module 10: Variants of RNN

## What this module is about

A plain RNN overwrites one fixed size state each step, so early content becomes unreadable. This module adds gates for selective write, read and forget, giving the LSTM and the GRU, then encoder decoder models with attention.

## Watch this, one short video

**StatQuest, Long short-term memory, clearly explained.** https://www.youtube.com/watch?v=YCzL96nL7j0

The three gates and the cell state, drawn rather than derived. This is the single most useful video for this module.

**3Blue1Brown, Attention in transformers, step by step.** https://www.youtube.com/watch?v=eMlx5fFNoYc

What an attention weight actually means and why it is a softmax over positions. Newer than the course's treatment, but the mechanism is the same.

The GRU has no video here. It is the LSTM with two gates and a tied forget gate, and the comparison table on this sheet is faster than watching one.

## Definitions you must be able to state

- **Selective write**: passing only part of each state element forward.
- **Selective read**: reading only part of the candidate into the cell state.
- **Selective forget**: dropping the least useful part of the previous state.
- **LSTM**: a gated recurrent network with an internal memory for long term dependencies.
- **GRU**: a variant with input and forget tied, no explicit forget gate.
- **Encoder decoder model**: one network encodes the input, another decodes it to an output sequence.
- **Concept vector**: the final encoder state h_T, also called thought vector or annotation.
- **Attention**: a distribution over input positions at each decoder step.
- **Context vector**: the weighted sum c_t of encoder states.

## Formulas

LSTM gates and states, as the slides write them:

$$
o_{t-1} = \sigma(W_o h_{t-2} + U_o x_{t-1} + b_o)
$$

$$
f_t = \sigma(W_f h_{t-1} + U_f x_t + b_f)
$$

$$
i_t = \sigma(W_i h_{t-1} + U_i x_t + b_i)
$$

$$
\tilde{s}_t = \sigma(W h_{t-1} + U x_t + b)
$$

$$
s_t = f_t \odot s_{t-1} + i_t \odot \tilde{s}_t
$$

$$
h_t = f_t \odot \sigma(s_t), \qquad \text{RNN}_{out} = h_t
$$

Here σ is the sigmoid, the circled dot is elementwise multiplication, s_t the cell state, s tilde the candidate, h_t the gated state passed forward. Two printing slips: U carries a zero subscript for U_o, and the last line prints f_t where the diagram uses o_t.

GRU, as the slides write it:

$$
o_t = \sigma(W_o s_{t-1} + U_o x_t + b_o)
$$

$$
i_t = \sigma(W_i s_{t-1} + U_i x_t + b_i)
$$

$$
\tilde{s}_t = \sigma\left(W (o_t \odot s_{t-1}) + U x_t + b\right)
$$

$$
s_t = (1 - i_t) \odot s_{t-1} + i_t \odot \tilde{s}_t
$$

Here o_t scales the previous state inside the candidate, i_t weights candidate against retained state, and one minus i_t replaces the forget gate because those gates are tied.

Attention score, weights and context vector:

$$
e_{jt} = f_{ATTN}(s_{t-1}, c_j)
$$

$$
\alpha_{jt} = \frac{\exp(e_{jt})}{\sum_{j=1}^{M} \exp(e_{jt})}
$$

$$
e_{jt} = V_{att}^{T} \tanh(U_{attn} s_{t-1} + W_{attn} c_j)
$$

$$
c_t = \sum_{i=1}^{n} \alpha_{ti} h_i, \qquad \alpha_{ti} = \frac{\exp(\mathrm{score}(s_{t-1}, h_i))}{\sum_{i'=1}^{n} \exp(\mathrm{score}(s_{t-1}, h_{i'}))}
$$

Here s_{t-1} is the decoder state, h_i the encoder state at position i, n the input length, and V_att, U_attn, W_attn extra learned parameters.

## Worked numbers from the slides

Given a equal to 1, b equal to 3, c equal to 5 and d equal to 11, compute ac times the sum bd plus a, then add ad. The board holds three statements.

| step | statement | value |
|---|---|---|
| 1 | ac | 5 |
| 2 | bd | 33 |
| 3 | bd + a | 34 |
| 4 | ac times bd + a | 170 |
| 5 | ad | 11 |
| 6 | ad + that product | 181 |

Writing steps 1 and 2 is selective write, reading step 2 at step 3 is selective read, and erasing the least useful entry is selective forget.

For main ghar ja raha hoon to I am going home, the attention rows are t1 1 0 0 0 0, t2 1 0 0 0 1, t3 0 0 0.5 0.5 0, t4 0 1 0 0 0.

The gate figure has state minus 1.4, minus 0.4, 1, minus 2, input gate 0.8, 0.66, 0.1, 0.71, forget gate 0.9, 0.7, 0.9, 0.8 and resulting state minus 1.5, 0.2, 1, minus 1.9. The extraction lost the column alignment, so memorize the equations, not the digits.

## Comparisons and traps

| Property | LSTM | GRU |
|---|---|---|
| Gates | three, output o, input i, forget f | two, o and i, no explicit forget gate |
| State | cell state s_t plus gated state h_t | single state s_t |
| Parameters | three sets of gate weights | two sets of gate weights |
| Preferred when | no preference rule in the slides | called the simpler equally popular variant |

The gates of one LSTM cell, row by row:

| Gate | Symbol | What it controls |
|---|---|---|
| Output | o | how much state is written forward |
| Forget | f_t | how much of s_{t-1} survives into s_t |
| Input | i_t | how much of the candidate is read into s_t |

Three traps.

1. The input gate scales the candidate, the forget gate scales the old state.
2. The GRU feeds s_{t-1} to its gates and keeps no separate cell state.
3. Attention parallelises across input positions, encoder states cannot, since h_i depends on h_{i-1}.

## Ten likely closed-book questions

1. What does the whiteboard example show?
Answer: A fixed size store overwritten each step loses earlier content.
Reason: The board fills and new writing overwrites it.

2. Name the three operations that fix it.
Answer: Selective write, selective read, selective forget.
Reason: Each is motivated separately.

3. Write the LSTM cell state update.
Answer: s_t = f_t odot s_{t-1} + i_t odot s tilde.
Reason: Selective read and forget meet here.

4. Which gate decides how much previous state survives?
Answer: The forget gate f_t.
Reason: It multiplies s_{t-1} directly.

5. How does the GRU avoid a forget gate?
Answer: It ties input and forget, using one minus i_t.
Reason: The slides say the two gates are tied.

6. What is s_0 in an encoder decoder model?
Answer: The final encoder state h_T, the concept or thought vector.
Reason: The decoder starts from one summary vector.

7. Write the attention weight and say what it means.
Answer: α_jt is a softmax over scores of s_{t-1} with c_j, the focus on input word j for output word t.
Reason: The slide defines it as a softmax of scores.

8. What does the attentive decoder receive at step t?
Answer: Previous state, previous word embedding, concept vector and c_t.
Reason: The slide writes s_t as an RNN of those.

9. Why can attention be parallelised but not the encoder?
Answer: All h_i exist once s_{t-1} is known, while h_i depends on h_{i-1}.
Reason: The slides answer yes then no.

10. Name the six applications.
Answer: Machine translation, image captioning, text entailment, transliteration, document summarization, video captioning.
Reason: These are the six worked setups.

## If you only remember five things

1. A fixed size state that is overwritten needs selective write, read and forget.
2. The LSTM updates its cell state as forget times old state plus input times candidate.
3. The GRU drops the explicit forget gate by tying it to the input gate.
4. An encoder decoder model compresses the input into h_T, and attention feeds a weighted sum c_t instead.
5. Attention weights parallelise across input positions, encoder states do not.
