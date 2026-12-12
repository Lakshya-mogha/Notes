# The real papers: verified numerical key

Every numerical from both DA302 proctored tests, restated in plain words, worked, and answered. These are the 16 questions worth 4 marks each, 32 of the 56 marks per paper. Both saved attempts left all of them blank.

Rounding follows what each question asks for. The arithmetic was computed, not estimated.

## PT-01

**Q1. SegNet encoder parameters.** VGG-16 has 134 million. SegNet's encoder drops the fully connected layers, so the count falls to the convolution weights only. Answer: **14.7** million.

**Q2. RNN output dimension.** Four symbols in the vocabulary, d, e, p and stop. The output layer emits one score per symbol, so the softmax is over the whole vocabulary. Answer: **k = 4**.

**Q3. Gradient with respect to a weight, three factors.** The chain is the error derivative at the unit, times the activation slope, times the input to that weight.

$$0.0371 \times 0.2413 \times 0.05 = 0.000448$$

To five decimal places, answer **0.00045**. This is the same chain as the w1 gradient in module 4, where the slides print 0.00045 and a later slide prints 0.00043.

**Q4. VGG-16 CONV3-64 parameters, biases excluded.** 64 filters, each 3 by 3 over 3 input channels.

$$3 \times 3 \times 3 \times 64 = 1728$$

Answer **1728**. If the question had included biases it would be 1728 plus 64.

**Q5. LeNet-5 S2 trainable parameters.** Six feature maps, and the question states one weight and one bias per filter map.

$$6 \times (1 + 1) = 12$$

Answer **12**. Pooling normally has no parameters, which is exactly why the question spells out the assumption.

**Q6. Sensitivity for Class 3.** Sensitivity is recall, so true positives over true positives plus false negatives.

$$\frac{17}{17 + 170} = \frac{17}{187} = 0.090909$$

To four decimal places, answer **0.0909**.

**Q7. Convolution FLOPs, biases excluded.** Input depth 3, output 32 by 32 with 32 filters of size 3 by 3. Two taps per multiply and accumulate.

$$32 \times 32 \times 32 \times \left(2 \times 3 \times 3 \times 3\right) = 32768 \times 54 = 1769472$$

Answer **1769472**.

**Q8. Dense layer FLOPs from a counted breakdown.** Nine parameter additions, three bias additions, twelve multiplications. FLOPs here means every operation counted once.

$$9 + 3 + 12 = 24$$

Answer **24**.

## PT-02

**Q1. Specificity for the second class.** Rows are actual, columns are predicted, so the matrix is

$$\begin{bmatrix} 12 & 102 & 93 \\ 112 & 23 & 77 \\ 83 & 92 & 17 \end{bmatrix}$$

True positives for class 2 are the diagonal entry 23. False negatives are the rest of that row, 112 plus 77 is 189. False positives are the rest of that column, 102 plus 92 is 194. True negatives are every cell outside the row and column, 12 plus 93 plus 83 plus 17 is 205.

$$Specificity = \frac{TN}{TN + FP} = \frac{205}{205 + 194} = \frac{205}{399} = 0.5138$$

To two decimal places, answer **0.51**.

**Q2. LTP lower pattern descriptor.** Weights are top left 8, top 4, top right 2, right 1, bottom right 128, bottom 64, bottom left 32, left 16. The pattern marks, in that order, 0, 0, 1, 0, 1, 1, 0, 0.

$$2 + 128 + 64 = 194$$

Answer **194**.

**Q3. Momentum update.** The standard form is u equals gamma times the previous u plus eta times the gradient, and the weight moves by minus u.

$$u_t = 0.9 \times 3.0 + 0.05 \times 8.0 = 3.1$$
$$w_{t+1} = 15.0 - 3.1 = 11.9$$

Answer **11.9**.

**Q4. Filter gradient, cross-correlation.** The gradient with respect to a filter element is the input patch lined up with each output position, weighted by the upstream gradient. For element row 2 column 1, the four aligned input values are 3, 1, 2 and 0.

$$\frac{\partial L}{\partial F_{21}} = 2(3) + (-1)(1) + 1(2) + 3(0) = 6 - 1 + 2 = 7$$

Answer **7**.

**Q5. Receptive field through four layers.** Start at 1 with jump 1.

Conv 3 by 3, stride 1 gives 1 plus 2 is 3, jump stays 1.

Max pool 2 by 2, stride 2 gives 3 plus 1 is 4, jump becomes 2.

Conv 3 by 3, stride 1 gives 4 plus 4 is 8, jump stays 2.

Dilated conv with dilation 3 has effective kernel 3 plus 4 is 7, so 8 plus 12 is 20.

Answer **20**.

**Q6. Group normalisation, elements per group.** The volume has 16 channels at 8 by 8, split into 4 groups, so 4 channels per group.

$$4 \times 8 \times 8 = 256$$

Answer **256**.

**Q7. Kernel size for a single dilated layer.** Four consecutive 3 by 3 layers at stride 1 span 1 plus 4 times 2, which is 9. A dilated kernel of size K with rate 4 spans 4 times the quantity K minus 1, plus 1. Set that to 9 and K minus 1 is 2.

Answer **K = 3**.

**Q8. Output size through four stages.** Apply floor of, size minus kernel plus twice padding, all over stride, plus one, at each stage.

Conv1, 7 by 7, stride 2, padding 3, on 256 gives 128.

MaxPool1, 3 by 3, stride 2, padding 1, on 128 gives 64.

Conv2, 3 by 3, stride 1, padding 1, on 64 gives 64.

Conv3, 3 by 3, stride 2, no padding, on 64 gives 31.

Answer **31**.

## The eight numerical types these papers use

Every one of the sixteen fell into one of these. Drill exactly these and nothing else.

Parameter count of a convolution layer, with and without bias. Asked twice.

Parameter count of a pooling layer under a stated assumption. Asked once, and the assumption is the whole question.

Convolution FLOPs from a formula. Asked twice, once with a counted breakdown instead of a formula.

Output size through a pipeline of conv and pooling stages. Asked once, four stages, and the floor matters.

Receptive field with a dilated layer in the stack. Asked twice.

Group normalisation element count. Asked once.

Filter gradient by cross-correlation. Asked once.

Classification metrics from a confusion matrix, specificity and sensitivity. Asked twice.

Plus one older-style descriptor question, the LTP lower pattern, which is just weighted sums of eight bits.
