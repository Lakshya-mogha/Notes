# Module 6: Convolutional neural networks

## What this module is about

It explains why a plain neural network struggles with images, and how convolution answers each problem. It covers convolution variants, receptive field arithmetic, and four normalisation methods.

## Watch this, one short video

**3Blue1Brown, But what is a convolution?** https://www.youtube.com/watch?v=KuXjwB4LzSA

About twenty minutes. Watch the sliding window part only, the last third is about the fast Fourier trick and is not in this course.

**StatQuest, Image classification with CNNs.** https://www.youtube.com/watch?v=HGwBXDKFk9I

About sixteen minutes, and closer to the exam than 3Blue1Brown here, because it does the arithmetic on small grids the way a numerical question will.

## Definitions you must be able to state
- **Feature limitation**: a plain network needs hand supplied features.
- **Complexity limitation**: a dense layer over large images needs millions of weights.
- **Invariance limitation**: a plain network barely tolerates shift and scaling.
- **Convolution**: sliding a filter over the input, taking dot products to extract features.
- **Filter**: a learnable weight volume spanning the input depth, producing one feature map.
- **Pooling**: reducing each spatial block to one value, maximum or mean.
- **Receptive field**: the input region that can affect one neuron.
- **Dilation rate**: spacing between filter taps, enlarging the field with no new weights.
- **Depth-wise separable convolution**: one filter per channel, then a 1 by 1 pointwise step.
- **Transpose convolution**: an up-sampling operation that reverses convolution.
- **Internal covariate shift**: the change in a layer's input distribution during training.

## Formulas

Output size:

$$\text{output size} = \frac{N - K + 2P}{S} + 1$$

$N$ is the input, $K$ the filter, $P$ the padding, $S$ the stride. A larger stride shrinks the output, padding grows it.

Padding that preserves size:

$$P = \frac{K-1}{2}$$

A 3 by 3 needs 1, 5 by 5 needs 2, 7 by 7 needs 3.

Parameter count:

$$\text{parameters} = (K \times K \times D_1 + 1) \times F$$

$D_1$ is input depth, $F$ the filter count, the 1 is bias.

Receptive field:

$$R_l = R_{l-1} + (K_l - 1)\, j_{l-1}, \qquad j_l = j_{l-1}\, S_l$$

$R_l$ is the field at layer $l$, $R_{l-1}$ the previous, $K_l$ the kernel, $j_{l-1}$ the jump, $S_l$ the stride.

Generic normalization:

$$\hat{x} = \frac{x - \mu}{\sigma}$$

$x$ is the value, $\mu$ the mean, $\sigma$ the standard deviation.

Batch normalization:

$$\mu_B = \frac{1}{m}\sum_{t=1}^{m} x_t, \qquad \sigma_B^2 = \frac{1}{m}\sum_{t=1}^{m}(x_t - \mu_B)^2$$

$$\hat{x}_t = \frac{x_t - \mu_B}{\sqrt{\sigma_B^2 + \epsilon}}, \qquad y_t = \gamma \hat{x}_t + \beta \equiv BN_{\gamma,\beta}(x_t)$$

$m$ is the batch size, $\mu_B$ its mean, $\sigma_B^2$ its variance, $\gamma$ and $\beta$ learnable scale and shift.

Layer, instance and group normalization:

$$\mu_N = \frac{1}{CHW}\sum_{i=1}^{C}\sum_{j=1}^{W}\sum_{k=1}^{H} x_{Nijk}, \qquad \mu_{NC} = \frac{1}{HW}\sum_{j=1}^{W}\sum_{k=1}^{H} x_{Njk}$$

$$\mu_{NG} = \frac{1}{C'HW}\sum_{i=1}^{C'}\sum_{j=1}^{W}\sum_{k=1}^{H} x_{NGijk}, \qquad C = G \cdot C'$$

Each applies $y = \gamma \hat{x} + \beta$, with $N$ the sample, $G$ groups, $C'$ channels each. Layer normalization averages all $C, H, W$ of one sample, instance $H, W$ of one channel, group normalization one group. The deck prints $1/CHW$ for instance variance.

## Worked numbers from the slides

- 16 by 16 image into 100 units: $256 \times 100 + 100 + 100 \times 26 + 26 = 28326$ weights.
- 256 by 256 greyscale through 1000, 500, 25 and 4 units: about 66 million weights.
- 32 by 32 by 3 input, 5 by 5 filter, 10 filters, stride 1, padding 2 gives $32 \times 32 \times 10$.
- Parameters there: $5 \times 5 \times 3 + 1 = 76$ per filter, so 760 in total.
- 2 by 2 pooling at stride 2 on the 4 by 4 block gives maxima 12, 7, 13, 14 and means 9, 5, 7, 8.
- Four 3 by 3 convolutions at stride 1 give fields 3, 5, 7, 9. At stride 2 they give 3, 7, 15, 31.
- Stride 1 convolutions with 2 by 2 max pooling after each give 3, 4, 8, 10, 18, 22, 38, 46.
- Dilated 3 by 3 kernels give fields 9, 25 and 49 for rates 1, 2, 3.
- Depth-wise separable with 3 by 3 kernels on 3 channels at 10 filters: normal 280, separable 70.
- Transpose convolution, 4 by 4 input, 3 by 3 kernel: 2 by 2 output 122, 148, 126, 134.

## Comparisons and traps

| Type | Idea | Cost and limitation |
|---|---|---|
| Normal | Channel and spatial work in one step | Most parameters of the variants |
| Dilated | Spaced taps enlarge the field for free | Loses detail at high rates |
| Depth-wise | One filter per channel, no mixing | Cannot combine channels |
| Depth-wise separable | Depth-wise then 1 by 1 pointwise | Far cheaper, 70 against 280 |
| Transpose | Spreads values through the flipped kernel | Up-sampling only |
| Deformable | Learns offsets off the grid | Extra learning, built for shape variation |

Traps. Standard convolution has fixed grid fields, the motive for deformable ones. Slide 81 labels separable numbers as depth-wise, and slide 82 answers "not possible to calculate". Zero padding creates black edges, replicate padding extends nearest pixels.

## Ten likely closed-book questions

1. Name the three limits of a plain network.
Answer: hand features, huge parameter count, little shift invariance. Reason: slides 14 to 18.
2. Why does a filter span the full input depth?
Answer: it mixes all channels, so a 5 by 5 filter on 3 channels is 5 by 5 by 3. Reason: slide 23.
3. State the output size formula.
Answer: $(N - K + 2P)/S + 1$. Reason: slide 36.
4. Parameters in a 5 by 5 by 3 convolution, 10 filters?
Answer: 760, from 76 per filter. Reason: slide 38.
5. Which padding preserves spatial size?
Answer: $P = (K-1)/2$. Reason: slide 31.
6. Max against average pooling?
Answer: max keeps the largest value, average the mean. Reason: slide 42.
7. What is a receptive field and how does it grow?
Answer: the input region affecting a neuron, growing 3, 5, 7, 9. Reason: slides 55 and 57.
8. Why does pooling grow the field faster?
Answer: it doubles the effective step, reaching 46 by 46. Reason: slide 61.
9. Two steps of depth-wise separable convolution?
Answer: one filter per channel, then a 1 by 1 pointwise step. Reason: slide 76.
10. Layer against batch normalization?
Answer: layer normalises one sample's features and ignores batch size. Reason: slide 133.

## If you only remember five things

1. Convolution learns its filters and shares weights, killing the parameter explosion.
2. Every spatial size is $(N - K + 2P)/S + 1$ and every layer holds $(K \times K \times D_1 + 1) \times F$ parameters.
3. The field grows by $R_l = R_{l-1} + (K_l - 1) j_{l-1}$, and stride or pooling speeds it up.
4. Dilation buys context, separable cheapness, transpose resolution, deformable flexibility.
5. Normalisation types differ only in averaged axes, and only batch norm depends on batch size.
