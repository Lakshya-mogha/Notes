# Module 7: CNN backpropagation and computational analysis

## What this module is about

A CNN scores an image with a feature extraction block then a classification block, and learns by sending the loss gradient back through both. This module derives that backward pass, shows the filter gradient is itself a convolution, and counts parameters and FLOPs.

## Watch this, one short video

**CodeEmporium, Backpropagation by hand.** https://www.youtube.com/watch?v=12-HUfbyGso

The same hand computation as this module, worked through step by step, which is what the numerical section asks for.

**Deep Learning with Yacine, Learn backpropagation derivation step by step.** https://www.youtube.com/watch?v=p_domXuoW60

Use this if you want the derivation written out rather than narrated. Do not watch both, they cover the same ground.

## Definitions you must be able to state
- **Feature extraction block**: convolution then pooling layers, turning the image into feature maps.
- **Classification block**: fully connected layers and the output layer, turning feature maps into class scores.
- **Weights as templates**: early layers detect edges, middle layers textures, deep layers objects.
- **Forward pass**: computes each pre-activation from a window and the weights, then the loss.
- **Loss gradient**: derivative of the loss with respect to one output element, from the next layer.
- **Local gradient**: derivative of one output element with respect to one filter weight.
- **Learning rate**: the step size, written eta, that scales every gradient.
- **FLOPs**: floating point operations, where one addition or one multiplication counts as one.
- **Parameter count**: learnable weights plus biases.

## Formulas

One output element from a 3 by 3 filter. Here z1 is output, a an activation, w a weight.

$$ z_1 = a_1 w_1 + a_2 w_2 + a_3 w_3 + a_6 w_4 + a_7 w_5 + a_8 w_6 + a_{11} w_7 + a_{12} w_8 + a_{13} w_9 $$

Update rule. w-star is the new weight, w the old, eta the learning rate.

$$ w_i^{*} = w_i - \eta \frac{\partial L}{\partial w_i} $$

One weight serves four outputs. k indexes z1 to z4.

$$ \frac{\partial L}{\partial w_i} = \sum_{k=1}^{4} \frac{\partial L}{\partial z_k} \frac{\partial z_k}{\partial w_i} $$

Chain rule, first for one output, then summed over all outputs. Here F is the filter, O its output, L the loss, M the output count.

$$ \frac{\partial L}{\partial F} = \frac{\partial L}{\partial O} \cdot \frac{\partial O}{\partial F} \qquad \frac{\partial L}{\partial F_i} = \sum_{k=1}^{M} \frac{\partial L}{\partial O_k} \frac{\partial O_k}{\partial F_i} $$

Expanded for the top left weight, where the X values are inputs.

$$ \frac{\partial L}{\partial F_{11}} = \frac{\partial L}{\partial O_{11}} X_{11} + \frac{\partial L}{\partial O_{12}} X_{12} + \frac{\partial L}{\partial O_{21}} X_{21} + \frac{\partial L}{\partial O_{22}} X_{22} $$

The same sum is a convolution. X is the input and star is convolution.

$$ \frac{\partial L}{\partial F} = X * \frac{\partial L}{\partial O} $$

Parameters P of a convolution layer. kh kw are filter size, Cin and Cout the channel counts.

$$ P = \left[ k_h k_w C_{in} + 1 \right] C_{out} $$

FLOPs of a convolution layer. Hout Wout are output size, the bracket counts a multiply and add per tap.

$$ \mathrm{FLOPs} = H_{out} W_{out} C_{out} \left[ 2 k_h k_w C_{in} \right] $$

FLOPs of a dense layer. Nin and Nout are fan in and fan out.

$$ \mathrm{FLOPs} = 2 \left[ N_{in} N_{out} \right] $$

## Worked numbers from the slides

Pages 81 and 87 use a 32x32x3 input for 10 classes, two 3x3 convolutions of 32 and 64 channels at stride 1 with padding, and pooling at stride 2, then 128 dense neurons and 10 outputs.

Parameters, page 81:

- Conv1: 3x3x3 + 1 = 28 per filter, 28 x 32 = 896.
- Conv2: 3x3x32 + 1 = 289 per filter, 289 x 64 = 18,496.
- Max pool 2x2 stride 2: no parameters.
- FC 16,384 to 128: 16,384 x 128 + 128 = 2,097,280.
- Output 128 to 10: 128 x 10 + 10 = 1,290.
- Total: 896 + 18,496 + 2,097,280 + 1,290 = 2,117,962, about 2.12M.

FLOPs, page 87:

- Conv1: output 32x32x32, FLOPs = 32 x 32 x 32 x 2 x 3 x 3 x 3 = 1,769,472.
- Conv2: output 32x32x64, FLOPs = 32 x 32 x 64 x 3 x 3 x 32 = 37,748,736.
- FC 16,384 to 128: 2 x 16,384 x 128 = 4,194,304.
- Output 128 to 10: 2 x 128 x 10 = 2,560.
- Total: about 43,715,072.

Small example, pages 82 to 86: one output needs 9 multiplications and 8 additions plus 1 for bias, so 18 FLOPs. Four outputs give 72. The dense layer needs 9 additions plus 3 for biases and 12 multiplications, so 24.

Two text faults on page 87. The Conv2 line prints the factor 2 only in its total, not its expression. Its output is also printed as 32x32x64, ignoring the pooling the description applies. On pages 37 to 43 the layout splits each final input symbol from its subscript.

## Comparisons and traps

| Quantity | Counts | Grows with | Unaffected by |
|---|---|---|---|
| Parameters, convolution layer | kh kw Cin Cout plus Cout biases | filter area, both channel counts | input image size |
| FLOPs, convolution layer | Hout Wout Cout times two taps per channel | output area, filter area, channel counts | nothing |
| Parameters, fully connected layer | Nin Nout plus Nout biases | both layer widths | input image size |
| FLOPs, fully connected layer | two per connection | both layer widths | flattened spatial layout |
| Pooling layer | no learnable weights | output area only | parameter budget |

Traps. Pooling has no parameters but still costs FLOPs. Parameters are dominated by the dense layer, 2,097,280 of 2,117,962, while FLOPs by Conv2, 37,748,736 of about 43,715,072. Do not swap those. The filter gradient convolves the input with the loss gradient, not the filter.

## Ten likely closed-book questions

1. What are the two blocks of a CNN classifier?
Answer: convolution and pooling, then dense layers. Reason: the diagram splits at flattening.

2. Write the weight update rule.
Answer: w-star equals w minus eta times the partial of L with respect to w. Reason: page 24 states it.

3. Why does one weight's gradient sum four terms?
Answer: the weight is reused at four output positions. Reason: every path to the loss is added.

4. What is the local gradient for a filter?
Answer: the partial of O with respect to F. Reason: the loss gradient comes from the next layer.

5. What operation computes the filter gradient?
Answer: convolution of input X with the loss gradient. Reason: the F11 to F22 sums show it.

6. State the convolution FLOP formula.
Answer: Hout Wout Cout times two times kh kw Cin. Reason: one multiply and add per tap.

7. How many parameters does Conv2 have here?
Answer: 18,496. Reason: 289 per filter times 64 filters.

8. What dominates parameters in the worked example?
Answer: the dense layer, 2,097,280 of 2,117,962. Reason: flattening gives 16,384 inputs.

9. What dominates FLOPs there?
Answer: Conv2, 37,748,736 of about 43,715,072. Reason: output is still spatially large there.

10. Which quantity ignores image size?
Answer: convolution parameter count. Reason: filter shape does not depend on resolution.

## If you only remember five things

1. The forward pass is a dot product per window, and the backward pass walks the same sum in reverse.
2. Every weight gradient sums loss gradient times local gradient over all outputs that used it.
3. That sum is a convolution of the input with the incoming loss gradient.
4. Parameters come from filter shape and channels, FLOPs from output size, filter size and channels.
5. The worked network has 2,117,962 parameters and about 43,715,072 FLOPs.
