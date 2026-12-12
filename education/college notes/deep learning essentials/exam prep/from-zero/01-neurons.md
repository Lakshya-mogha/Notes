# Lesson 1: what a neuron actually does

## Watch first, then read this

3Blue1Brown, But what is a neural network? https://www.youtube.com/watch?v=aircAruvnKk

If that feels too abstract after five minutes, use Deep Learning by Hand, part 1, which does the forward pass with numbers: https://www.youtube.com/watch?v=rB8jXVfU7DQ

Read this with a pen. Nothing here needs anything you have not done in school. If a sentence uses a symbol, the symbol is explained in the same paragraph.

## Start with a decision you already make

You look at a fruit and decide whether it is an apple. You are not running a formula in your head. But if we wanted a machine to do it, we would have to write down what matters.

Two things matter here. How red it is, and how round it is. Call redness 0.8 and roundness 0.6, on a scale from 0 to 1.

A neuron is a very small version of that decision. It takes some numbers in, and produces one number out.

## The weighted sum, slowly

A neuron does three things in order.

First, it multiplies each input by its own weight. A weight says how much that input matters for this particular decision.

Second, it adds the results together, and adds one more number called the bias.

Third, it squashes the total into a fixed range.

With redness 0.8 weighted at 2, roundness 0.6 weighted at 3, and a bias of minus 3:

$$2 \times 0.8 + 3 \times 0.6 + (-3) = 1.6 + 1.8 - 3 = 0.4$$

That total, 0.4, is called the pre-activation, or the net value. It is just a number. Nothing has been decided yet.

The weight being larger for roundness means roundness matters more than redness. If we had used weights of 3 for redness and 2 for roundness, the total would have been 2.4 plus 1.2 minus 3, which is 0.6. The same fruit scores differently because the weights changed. That is the entire idea of a weight.

The bias is how trigger happy the neuron is. A bias of minus 3 means the inputs have to earn 3 before the total goes positive. A bias of zero means any input at all pushes it positive.

## Why squash it

0.4 is small. But supposing redness was 0.9 and roundness 0.9, the total would be 4.5. Supposing the weights were large, the total could be 400. That is inconvenient, because we want the output to mean something like a yes or a no.

So we pass the total through a function that squeezes any number at all into the range 0 to 1. The most common one is the sigmoid:

$$\text{out} = \frac{1}{1 + e^{-\text{net}}}$$

e is a fixed number, about 2.718. You do not need to compute it by hand. On your calculator it is SHIFT then ln.

Feed 0.4 in and you get 0.599. Feed 4.5 in and you get 0.989. Feed minus 4.5 in and you get 0.011. Big negative becomes near zero, big positive becomes near one, and zero becomes 0.5.

There are three other squashing functions you will meet. All of them are shapes, not ideas.

| Name | What it does to the total | Range |
|---|---|---|
| Sigmoid | squeezes smoothly | 0 to 1 |
| Tanh | squeezes smoothly, centred on zero | minus 1 to 1 |
| ReLU | keeps positive values, turns negatives into zero | 0 upward |

## A layer, then a network

One neuron gives one number. A layer is just several neurons looking at the same inputs, each with its own weights, each producing its own number. In the module 4 slides a layer has two neurons, so it produces two numbers.

A network is layers stacked, where the output of one layer becomes the input of the next.

That is all a feed forward network is. Numbers in, multiply and add, squash, feed the results to the next layer, repeat. The word forward refers to the direction the numbers travel.

## The module 4 network, computed by hand

You will see this exact network again in every remaining lesson, so let us compute one of its neurons properly.

It has two inputs, 0.05 and 0.10. It has two hidden neurons. The first hidden neuron uses weight 0.15 on the first input, 0.20 on the second input, and a bias of 0.35.

$$0.15 \times 0.05 + 0.20 \times 0.10 + 0.35 = 0.0075 + 0.02 + 0.35 = 0.3775$$

Squash it. Sigmoid of 0.3775 is 0.5933. So that hidden neuron outputs 0.5933.

The second hidden neuron uses weight 0.25 on the first input, 0.35 on the second input, and the same bias 0.35.

$$0.25 \times 0.05 + 0.35 \times 0.10 + 0.35 = 0.0125 + 0.035 + 0.35 = 0.3975$$

Sigmoid of 0.3975 is 0.5981. Note that this bias is shared by both hidden neurons. Slides often draw one bias per layer, not one per neuron.

Now the output layer reads those two numbers, 0.5933 and 0.5981, as its inputs. Its first neuron uses weight 0.40 on the first, 0.50 on the second, bias 0.60.

$$0.40 \times 0.5933 + 0.50 \times 0.5981 + 0.60 = 0.2373 + 0.2991 + 0.60 = 1.1364$$

Sigmoid of 1.1364 is 0.7570. That is the network's answer for the first output.

Nothing in that was a new idea. It was the same three steps, three times.

## Why anyone cares about the weights

The network is just arithmetic. It can only be useful if the weights are good. Nobody works them out by hand, because a real network has millions of them.

That is what the next lesson is about. Training means finding weights that make the output close to the right answer, and the only tool we have is a way to tell whether a weight should go up or down.

## Check yourself, answers below

1. A neuron gets input 2 with weight 3, input 4 with weight minus 1, and bias 1. What is its net value?
2. Same neuron, sigmoid output. Is it above or below 0.5?
3. What does a large negative bias do to a neuron?
4. Why does the network need a squashing function at all?
5. In the module 4 network, the hidden bias 0.35 is added to both hidden neurons. What happens to the net values if it were 0 instead?

Answers.

1. Six minus four plus one is 3.
2. Sigmoid of 3 is about 0.95, so above 0.5.
3. It makes the neuron hard to fire, because the inputs must overcome it before the total goes positive.
4. Without it the output of every neuron could be any number, so the output would not look like a probability or a decision, and stacking layers would not help.
5. Both net values drop by 0.35, to 0.0275 and 0.0475, so both outputs fall close to 0.51, which is nearly no decision at all.
