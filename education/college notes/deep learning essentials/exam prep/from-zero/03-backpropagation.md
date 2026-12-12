# Lesson 3: backpropagation, which is just the chain rule

## Watch first, then read this

3Blue1Brown, Backpropagation, intuitively: https://www.youtube.com/watch?v=Ilg3gGewQ5U

Only if you want the calculus made explicit, watch the next chapter, https://www.youtube.com/watch?v=tIeHLnjs5U8

The interactive walkthrough in the folder above this one, `backprop-walkthrough.html`, is the numbers version of this lesson.

Lesson 2 got you as far as this: to improve a weight you need its slope, the rate at which the loss changes when that weight changes. For the output layer that slope is easy. For weights buried in the middle it is not, because a hidden weight never touches the loss directly. It touches a hidden neuron, which touches the output, which touches the loss.

Backpropagation is the bookkeeping that gets those buried slopes, and it is not a new idea. It is the chain rule, applied once per layer, from the output backwards. That is why it is called back propagation.

## The chain rule, in one paragraph

If A affects B, and B affects C, then the rate at which A affects C is the rate at which A affects B, multiplied by the rate at which B affects C.

That is it. In symbols, if c depends on b and b depends on a:

$$\frac{dc}{da} = \frac{dc}{db} \times \frac{db}{da}$$

The slides write this as a product of partial derivatives, which scares people. It says exactly the sentence above.

## Proof that this is not hand waving

Take the smallest possible network. One input, value 1. One weight, value 2. One sigmoid. Target 1.

$$\text{net} = 2 \times 1 = 2, \qquad \text{out} = \frac{1}{1+e^{-2}} = 0.8808$$

$$\text{loss} = \frac{1}{2}\left(1 - 0.8808\right)^2 = 0.0071$$

Now do it the dumb way. Nudge the weight to 2.001 and recompute everything.

$$\text{net} = 2.001, \qquad \text{out} = 0.8809, \qquad \text{loss} = 0.007092$$

The loss fell by about 0.0000125 when the weight rose by 0.001. So the slope is about minus 0.0125.

Now do it with the chain rule. Three factors, one per link in the chain.

The loss depends on the output, and the slope of a squared error is minus the residual, so minus 0.1192.

The output depends on the net value, and the slope of the sigmoid at an output of 0.8808 is 0.8808 times 0.1192, which is 0.1050.

The net value depends on the weight, and its slope is the input, which is 1.

Multiply them.

$$-0.1192 \times 0.1050 \times 1 = -0.0125$$

The same answer, in one line, without recomputing the network. That is the whole value of the chain rule. On a real network you cannot afford to nudge a million weights and rerun everything, so you multiply instead.

## The two slopes you will use forever

The slope of the sigmoid, with respect to its net value, is

$$\text{out} \times \left(1 - \text{out}\right)$$

Notice this is written in terms of the output you already computed in the forward pass. You do not have to recompute the exponential. At an output of 0.8808 the slope is 0.1050. At an output of 0.5 the slope is 0.25, which is the largest it can ever be. At an output of 0.99 the slope is 0.0099, almost nothing.

That last point matters more than it looks. When a sigmoid saturates, its slope collapses to nearly zero, so it stops learning. That is the reason people moved to ReLU.

The slope of the squared error with respect to the output is

$$-\left(\text{target} - \text{output}\right)$$

Minus the residual. If the output is below target the residual is positive, so the slope is negative, so increasing the output would reduce the loss. The sign is doing its job.

## Backward through two neurons

Now one hidden layer, to see the chain get longer. Input 1. First weight 0.8. Second weight 1.5. Target 1.

Forward.

$$\text{hidden net} = 0.8, \qquad \text{hidden out} = 0.6900$$

$$\text{output net} = 1.5 \times 0.6900 = 1.0350, \qquad \text{output} = 0.7379, \qquad \text{loss} = 0.0344$$

Backward. The second weight is closest to the loss, so start there. It is the same three factors as before, except the input to that weight is now the hidden output rather than 1.

$$\frac{\partial L}{\partial w_2} = -0.2621 \times 0.1934 \times 0.6900 = -0.0350$$

where minus 0.2621 is minus the residual, and 0.1934 is 0.7379 times 0.2621, the sigmoid slope at the output.

Now the first weight. Its chain has one extra link, and this is the step people get wrong, so read it slowly.

The first weight affects the hidden net. The hidden net affects the hidden output. The hidden output affects the output net, through weight 1.5. The output net affects the output. The output affects the loss.

So the product is: what the loss feels per unit of output net, times the weight it must cross to reach the hidden output, times the sigmoid slope at the hidden neuron, times the input.

$$\frac{\partial L}{\partial w_1} = \left(-0.2621 \times 0.1934 \times 1.5\right) \times \left(0.6900 \times 0.3100\right) \times 1 = -0.0163$$

Check it the dumb way again. Nudge the first weight to 0.801, recompute, and the loss falls by 0.0000163 per 0.001. Minus 0.0163. It matches.

## The pattern, stated as three rules

Everything above collapses into three rules, and the slides use exactly these.

The error signal at the output neuron, usually written delta, is minus the residual times the sigmoid slope.

$$\delta_{\text{out}} = -\left(\text{target} - \text{out}\right) \times \text{out}\left(1-\text{out}\right)$$

The gradient for any weight is its delta times the value on the other side of the wire, meaning the activation feeding into it.

$$\frac{\partial L}{\partial w} = \delta \times \text{input below that weight}$$

The error signal at a hidden neuron is the sum, over every wire leaving it, of the next neuron's delta times the weight on that wire, all multiplied by the hidden neuron's own sigmoid slope.

$$\delta_{\text{hidden}} = \left(\sum \delta_{\text{next}} \times w_{\text{next}}\right) \times \text{out}\left(1-\text{out}\right)$$

That sum is the part with no equivalent in a one path chain. A hidden neuron usually feeds several neurons in front of it, so it is blamed by all of them, and the chain rule says the total blame is the sum.

## The module 4 network, end to end

This is the same list the interactive walkthrough shows. Inputs 0.05 and 0.10. Targets 0.01 and 0.99. Learning rate 0.5.

Forward. Hidden 0.5933 and 0.5981. Output 0.7570 and 0.7678. Loss 0.3037.

Delta at the first output neuron. Residual is 0.01 minus 0.7570, which is minus 0.7470. Slope is 0.7570 times 0.2430, which is 0.1839.

$$\delta_{o1} = 0.7470 \times 0.1839 = 0.1374$$

Gradient for the weight from the first hidden neuron to that output neuron. The value on the other side is 0.5933.

$$0.1374 \times 0.5933 = 0.0815$$

Update, at learning rate 0.5.

$$0.40 - 0.5 \times 0.0815 = 0.3593$$

Now the hidden neuron. It feeds both output neurons, so it gets blame from both. The first path gives 0.1374 times 0.40, which is 0.05496. The second output neuron's delta is 0.2222 times 0.1783, which is 0.0396, and it is negative, so that path gives minus 0.0396 times 0.45, which is minus 0.0178.

The two paths sum to 0.0371. Multiply by the hidden neuron's slope, which is 0.5933 times 0.4067, giving 0.2413.

$$0.0371 \times 0.2413 = 0.00895$$

Gradient for the weight from the first input to that hidden neuron. The value on the other side is 0.05.

$$0.00895 \times 0.05 = 0.00045$$

Update.

$$0.15 - 0.5 \times 0.00045 = 0.1498$$

The slide prints 0.1497 for that last number, a rounding difference. Either is accepted.

## One rule that examiners like to ask about

No weight changes until every gradient has been computed.

If you updated the first weight halfway through, the later gradients would be computed from a mixture of old and new weights, and the whole pass would describe a network that never existed. So the pass collects all gradients first, then applies them together.

## What you can now do

You can take any small network, run it forward with numbers, and run it backward to get a gradient for every weight. That is the skill the numerical section asks for, and it is worth four marks a question.

Next lesson takes the same three rules and applies them to an operation that only looks at a few numbers at once, which is what makes convolutional networks cheap.

## Check yourself, answers below

1. The sigmoid output is 0.9. What is its slope?
2. The target is 0.3 and the output is 0.6. What is minus the residual, and which way should the output move?
3. A weight is 0.5, its delta is 0.2, and the activation feeding it is 0.4. What is the gradient?
4. Why does a hidden neuron's delta contain a sum?
5. In the module 4 network, why is the output layer's weight gradient 0.0815 while the hidden layer's is 0.00045, a difference of nearly two hundred times?

Answers.

1. 0.9 times 0.1, so 0.09. Almost saturated, so it learns slowly.
2. Minus 0.3 is minus 0.3. The output should move up, towards the target.
3. 0.2 times 0.4 is 0.08.
4. Because that neuron usually sends its output to several neurons in front of it, so the loss reaches back to it along several paths, and the chain rule adds the contribution of each.
5. Two reasons compounding. The hidden neuron's delta already carries the saturation of its own sigmoid, and its gradient is multiplied by an input of only 0.05 rather than 0.59.
