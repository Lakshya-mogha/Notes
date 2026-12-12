# Lesson 2: how a network learns

## Watch first, then read this

3Blue1Brown, Gradient descent, how neural networks learn: https://www.youtube.com/watch?v=IHZwWFHWa-w

The arithmetic version, if you want it done step by step on a graph: StatQuest, Gradient descent step by step, https://www.youtube.com/watch?v=sDv4f4s2SB8

Lesson 1 ended with a problem. A network is arithmetic, and its answers are only as good as its weights. Nobody can work out millions of weights by hand. So how does training find them?

The short answer is trial, measurement, and a small nudge in the better direction. This lesson builds that sentence properly.

## Step one, measure how wrong you are

Compare the network's answer to the answer it should have given.

The module 4 network gave 0.7570 for its first output. The correct answer for that output was 0.01. So it was wrong by about 0.75. That is a big miss.

We turn that gap into a single number called the loss, so that one number can summarise how badly the network is doing overall. The most common choice here is to square the gap and add the gaps up, with a half in front:

$$\text{loss} = \frac{1}{2}\sum\left(\text{target} - \text{output}\right)^2$$

The second output got 0.7678 when the target was 0.99, so its gap was 0.2222.

$$\frac{1}{2}\left(0.01 - 0.7570\right)^2 + \frac{1}{2}\left(0.99 - 0.7678\right)^2 = 0.2790 + 0.0247 = 0.3037$$

So the network's total loss is 0.3037. Small is good, zero is perfect.

Why square, and why the half? The square makes every error positive, so a miss in either direction counts, and it punishes big misses more than small ones. The half is there because squaring brings a factor of two down when you differentiate, and the half cancels it. That is the only reason. If a question drops the half, every gradient doubles.

## Step two, ask which way each weight should move

Here is the only hard idea in this lesson, and it is not hard.

Take one weight. Change it by a tiny amount. See whether the loss goes up or down.

If the loss goes up when the weight goes up, the weight should go down. If the loss goes down when the weight goes up, the weight should go up. Do that for every weight and you can improve all of them at once.

That measurement is called the derivative, or the gradient. It is a slope. It tells you how fast the loss reacts to a nudge in that weight.

Example. Suppose a network had only one weight, and the loss happened to be

$$\text{loss} = w^2$$

At w equal to 3, the loss is 9. Nudge w up to 3.01, and the loss becomes 9.0601. So a nudge of 0.01 made the loss rise by 0.0601. Divide one by the other and the slope is about 6.

So at w equal to 3, increasing w increases the loss. To reduce the loss, move w down. That is the whole reasoning.

## Step three, move

The rule that does this automatically is

$$w_{\text{new}} = w - \eta \times \text{slope}$$

eta is the learning rate, a small number you choose. The minus sign is the part to understand: the slope points uphill, towards more loss, and we want less loss, so we go the other way.

With w equal to 3, slope 6 and eta 0.1:

$$w_{\text{new}} = 3 - 0.1 \times 6 = 2.4$$

Now the loss is 2.4 squared, which is 5.76. It was 9 before. One step improved it.

Repeat from 2.4. The slope there is 4.8, so the new weight is 2.4 minus 0.48, which is 1.92. The loss is now 3.69.

It is walking towards zero, which is where this particular loss is smallest, and it takes smaller steps as it gets close.

## Why the learning rate matters so much

Eta too small and you crawl, spending your whole training time making tiny progress.

Eta too large and you overshoot. With eta 1.0 in the example above, w goes from 3 to minus 3, and the loss is exactly as bad as before, just on the other side. With eta larger still, it bounces further out each time and the loss grows. That is divergence, and it is why training sometimes produces nonsense numbers.

Nothing in the algorithm tells you the right eta. You pick it and look at the loss.

## How many examples per step

The rule above said nothing about data. In practice the loss is an average over many examples, so there is a choice about how many examples to look at before moving a weight.

Look at every example before one step, and you have batch gradient descent. Slow and steady, expensive per step.

Look at one example, and you have stochastic gradient descent, SGD. Very fast, but each step is based on one example, so the direction is noisy.

Look at a small group, say thirty two examples, and you have mini batch descent. This is what nearly everyone actually uses, because it is less noisy than SGD and much cheaper than the batch version.

The slides word this as batch being expensive and SGD being noisy. Both statements are about the same trade off, seen from two sides.

## What you now know, and what is still missing

You know how to improve a weight once you know its slope. For the output layer, the slope is not hard to get, because the output is right there.

The problem is the weights buried in the middle of the network. Their effect on the loss is indirect. Changing a hidden weight changes a hidden neuron, which changes the output, which changes the loss. There is no single formula you can read off.

That is lesson 3. Backpropagation is the bookkeeping trick that gets those buried slopes correctly and cheaply, and it is nothing more than the chain rule applied layer by layer.

## Check yourself, answers below

1. A network has loss 2.0 for an example. It outputs 0.9 and the target is 0.5. What would the loss be if it used squared error without the half?
2. The slope of the loss with respect to a weight is minus 4. Should the weight go up or down?
3. eta is 0.5 and the slope is 2. What is the change in the weight?
4. Why does a very large learning rate make training worse rather than faster?
5. Which is noisier per step, SGD or mini batch, and why?

Answers.

1. Squared error is 0.4 squared, which is 0.16. With the half it would be 0.08. The question as stated gives one example, so there is no sum.
2. Up. The slope is negative, so increasing the weight lowers the loss.
3. The weight changes by minus 0.5 times 2, so it moves down by 1.
4. Because the step overshoots the minimum and lands on the other side, possibly further out than before, so the loss can grow instead of shrink.
5. SGD, because each step is computed from a single example, so the direction reflects that one example rather than the average.
