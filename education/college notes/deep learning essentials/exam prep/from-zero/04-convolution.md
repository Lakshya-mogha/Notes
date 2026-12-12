# Lesson 4: convolution, and why images changed everything

## Watch first, then read this

3Blue1Brown, But what is a convolution? https://www.youtube.com/watch?v=KuXjwB4LzSA

Then, closer to the exam arithmetic, StatQuest on image classification with CNNs: https://www.youtube.com/watch?v=HGwBXDKFk9I

## What you need from before

Lesson 1 gave you the neuron: multiply each input by a weight, add the results, add a bias, apply an activation. Lesson 2 gave the update rule, weight minus learning rate times slope, and lesson 3 showed backpropagation is the chain rule run backwards to supply that slope.

## The problem with feeding an image to a plain network

A colour image is a grid of numbers. Each square is a **pixel**, and each pixel holds three numbers, for red, green and blue. Those three parallel grids are called **channels**. A 256 by 256 colour image is therefore 256 times 256 times 3 numbers, which is 196,608 numbers.

To use the network from lesson 1, you flatten that grid into one line and connect every number to every unit of the first hidden layer. With 1000 units:

$$196{,}608 \times 1000 = 196{,}608{,}000$$

That is 196 million weights and 1000 biases, for one layer on one image.

The second problem is worse: computing power does not fix it. Flattening destroys the only structure an image has, which is that nearby pixels belong together. The network cannot know that input 7 and input 8 were side by side. If the cat moves four pixels left, every number changes and the network sees a new input. An edge learned at the top left also sits in weights tied to those positions, so the same edge at the bottom right is learned again. Each pattern is relearned at every location.

## The idea

A **filter** is a small grid of numbers that slides over the image. It is also called a **kernel**. A filter spans every input channel at once, so on colour a 5 by 5 filter is 5 by 5 by 3.

At each position it covers a window of the same size. It multiplies each number in the window by the number in the matching cell of the filter, adds the products, and writes the total into one cell of an output grid. That grid is a **feature map**, and each number says how strongly the filter's pattern appeared there.

How far it moves each step is the **stride**. At stride 1 it shifts one pixel right, then drops a row at the end of a row.

The numbers inside the filter are the weights, and gradient descent learns them like any other weight. The difference is that they do not change as the filter moves. The same nine numbers serve the top left and the bottom right.

That fixes both. It is cheaper, because the weight count depends on the filter size and not the image size. A 3 by 3 filter has 9 weights whether the image is 32 by 32 or 4000 by 3000. And it is sensible, because an edge looks the same wherever it appears. The network learns the edge once and finds it anywhere. This is **weight sharing**.

A layer uses many filters at once, say 10, each producing its own map. Those maps stack into a volume whose depth is its number of **channels**. Channel here just means one of those parallel grids.

A filter at the edge would hang off the picture, so you add a border of zeros. That border is **padding**. It also controls size. A 3 by 3 filter without padding turns 32 by 32 into 30 by 30, while one zero row and column per side keeps 32 by 32.

## The arithmetic, one position at a time

Take a 3 by 3 patch of image and a 2 by 2 filter.

$$\text{patch} = \begin{bmatrix} 2 & 1 & 0 \\ 5 & 3 & 1 \\ 8 & 6 & 4 \end{bmatrix}, \qquad \text{filter} = \begin{bmatrix} 1 & 0 \\ 0 & -1 \end{bmatrix}$$

Place it at the top left. It covers 2, 1, 5, 3. Multiply each by the matching filter number and add.

$$2 \times 1 = 2, \quad 1 \times 0 = 0, \quad 5 \times 0 = 0, \quad 3 \times -1 = -3$$

The sum is minus 1, the top left cell of the output.

Shift one column right. The window is now 1, 0, 3, 1.

$$1 \times 1 = 1, \quad 0 \times 0 = 0, \quad 3 \times 0 = 0, \quad 1 \times -1 = -1$$

The sum is 0, the top right cell.

Drop a row and go left. The window is 5, 3, 8, 6, so the sum is minus 1. Shift right again. The window is 3, 1, 6, 4, so the sum is minus 1.

$$\text{output} = \begin{bmatrix} -1 & 0 \\ -1 & -1 \end{bmatrix}$$

Four positions on a 3 by 3 patch give a 2 by 2 output. Each cell cost four multiplications and three additions. The bias is added at the end.

The filter subtracts the bottom right of the window from the top left, so it responds to change along the diagonal and gives zero where the image is flat. It is an edge detector, and it found the edge everywhere without being told where to look.

## The four things the exam asks

**Output size.** How big the map is after the filter finishes sliding. Input N, filter K, padding P, stride S.

$$\text{output size} = \left\lfloor \frac{N - K + 2P}{S} \right\rfloor + 1$$

Floor means round down, because a filter that does not fit at the end is dropped. With a 32 by 32 input, a 5 by 5 filter, padding 2 and stride 1: 32 minus 5 plus 4 is 31, divided by 1 is 31, plus 1 is 32. Change the stride to 2: 31 divided by 2 is 15.5, floor is 15, plus 1 is 16. Do the floor before the plus one, which is where people slip. Padding that preserves size is $P = \frac{K-1}{2}$, so a 3 by 3 needs 1 and a 5 by 5 needs 2.

**Parameter count.** How many learnable numbers the layer holds. Only filters and biases count, and the image size never appears.

$$\text{parameters} = \left(K^2 D_1 + 1\right) F$$

The bracket is the form to write in the exam: one filter's weights plus its single bias, all multiplied by the number of filters. Written out flat it is $K^2D_1F + F$, which is the same number.

D1 is the number of input channels and F is the number of filters. With a 5 by 5 filter on 3 input channels and 10 filters, one filter is 75 weights plus a bias, so 76, and ten of those is 760. Compare the 196 million above: the count fell by a factor of about 250,000.

**FLOPs.** How much arithmetic the layer performs, where each multiply or add counts as one operation.

$$\text{FLOPs} = H_{out} W_{out} C_{out} \times 2 k_h k_w C_{in}$$

Hout and Wout are the output height and width, Cout is output channels, kh and kw are filter height and width, Cin is input channels. The 2 is there because each tap does one multiply and one add. The course's first layer takes 32 by 32 by 3 in, with 32 filters of 3 by 3, padding 1 and stride 1, and outputs 32 by 32 by 32:

$$32 \times 32 \times 32 \times 2 \times 3 \times 3 \times 3 = 1{,}769{,}472$$

That layer stores only 896 parameters, so storage and arithmetic differ.

**Receptive field.** How much of the original image can affect one neuron. A second layer neuron reads several first layer neurons, so it sees a wider patch. The field R is that width, and the **jump** j is the spacing between neighbouring positions in original pixels.

$$R_l = R_{l-1} + \left(K_l - 1\right) j_{l-1}, \qquad j_l = j_{l-1} S_l$$

The added amount is the filter width minus one, multiplied by the jump.

Three 3 by 3 filters at stride 1. After layer 1 the field is 3 and the jump is 1. Layer 2 adds 2 times 1, giving 5. Layer 3 adds 2 again, giving 7.

The same filters at stride 2. After layer 1 the field is 3 but the jump becomes 2. Layer 2 adds 2 times 2, giving 7, and the jump becomes 4. Layer 3 adds 2 times 4, giving 15, and the jump becomes 8. Layer 4 adds 2 times 8, giving 31. Four layers now cover 31 pixels. That is why depth works on images. Early layers see edges. Late layers see whole objects.

## Pooling, and what it is for

For classification you care that a pattern was found, not exactly where. A cat is a cat three pixels left or right. **Pooling** enforces that by shrinking the map: it replaces each small block with one number, the largest for **max pooling** or the mean for **average pooling**. The block size is the pool size and the step is the stride.

Pool this 4 by 4 block with a 2 by 2 window at stride 2.

$$\begin{bmatrix} 8 & 7 & 5 & 3 \\ 12 & 9 & 5 & 7 \\ 13 & 2 & 10 & 3 \\ 9 & 4 & 5 & 14 \end{bmatrix}$$

Top left window 8, 7, 12, 9: max 12, mean 36 divided by 4 is 9. Top right 5, 3, 5, 7: max 7, mean 5. Bottom left 13, 2, 9, 4: max 13, mean 7. Bottom right 10, 3, 5, 14: max 14, mean 8.

$$\text{max} = \begin{bmatrix} 12 & 7 \\ 13 & 14 \end{bmatrix}, \qquad \text{average} = \begin{bmatrix} 9 & 5 \\ 7 & 8 \end{bmatrix}$$

A 4 by 4 map became 2 by 2, losing three quarters of its numbers.

Pooling has no parameters. There are no weights and no bias, only a fixed rule. It still costs computation, so only its parameters are free.

Pooling grows the field faster than convolution, because it doubles the jump. Stride 1 convolutions with 2 by 2 pooling after each give fields of 3, 4, 8, 10, 18, 22, 38, 46, against 3, 5, 7, 9 without pooling.

## Training a convolution

The filter numbers are weights, so the update rule applies unchanged. New weight equals old weight minus learning rate times the slope of the loss for that weight. Backpropagation supplies that slope exactly as in lesson 3.

The one wrinkle comes from sharing. A filter weight is used at every position, so it contributes to every output cell, and its gradient is the sum of those contributions. That sum works out as the input patch multiplied by the loss gradient at each position, added over positions. The exam phrase is that the filter gradient is the input convolved with the incoming loss gradient. You state it, you do not derive it.

## Check yourself, answers below

1. A 64 by 64 input, a 3 by 3 filter, padding 1 and stride 2. What is the output size?
2. Parameters in a 3 by 3 convolution with 64 input channels and 128 filters?
3. A layer outputs 16 by 16 by 32 from 16 input channels with a 3 by 3 kernel. FLOPs?
4. Two 5 by 5 convolutions at stride 1 in a row. Receptive field after the second?
5. Parameters in a 2 by 2 max pooling layer, and does it cost computation?
6. Why does reusing one filter at every position cut the parameter count so sharply?

Answers.

1. 64 minus 3 plus 2 is 63. Divided by 2 is 31.5, floor 31, plus 1 is 32.
2. One filter is 3 times 3 times 64, which is 576, plus 1 bias, so 577. Times 128 filters is 73,856.
3. 16 times 16 times 32 times 2 times 3 times 3 times 16, which is 2,359,296.
4. The first gives a field of 5 and a jump of 1. The second adds 4, so the field is 9.
5. Zero parameters, because max pooling has no weights. It still does comparisons, so it costs computation.
6. Because the count depends on filter size and channel counts, not image size. Nine weights are reused everywhere instead of a fresh nine at each position.
