# Deep learning, last minute

Plain text on purpose, so it reads on a phone with no maths rendering. Nothing important from modules 1 to 12 is left out.

## If you only have twenty minutes

Read in this order: module 4, module 6 arithmetic, module 5 optimisers, module 10 gates, module 9 vanishing gradients, module 8 architecture table. That covers the numerical section and most of the multiple-correct surface.

## Module 1: introduction

Deep learning learns its own features. Classical machine learning needs hand made features first. That single sentence is most of the module.

Feature extraction methods mentioned: LBP, LTP, HOG, SIFT, GLCM and Haralick features. LBP thresholds a local neighbourhood against the centre pixel and encodes the comparison as bits. LTP does the same with a tolerance band, giving an upper and a lower pattern.

Metrics. Accuracy = (TP+TN)/(TP+TN+FP+FN). Precision = TP/(TP+FP). Recall or sensitivity = TP/(TP+FN). Specificity = TN/(TN+FP). F1 = 2PR/(P+R).

MAE averages absolute errors. MSE averages squared errors, so it punishes outliers harder. RMSE is the square root of MSE, so it carries the same units as the target.

## Module 2: MP neuron and perceptron

McCulloch-Pitts neuron. Binary inputs, no weights, a fixed threshold. It fires when no inhibitory input is one and the excitatory sum is at least theta. For AND with n inputs, theta is n. For OR, theta is 1.

Perceptron. Real valued inputs, learnable weights and bias. It fires when the weighted sum is at least zero, with the bias folded in as a weight on a constant input of one.

Learning rule. w changes by eta times (target minus output) times input. It only changes when the prediction is wrong.

A single perceptron cannot do XOR, because one straight line cannot separate the classes. A network of perceptrons can.

Sigmoid neuron. Smooth, differentiable, output between 0 and 1. Guesswork fails because there are millions of parameters, so we need a method, not search.

## Module 3: gradient descent and feed forward networks

The update. w_new = w - eta times the gradient. Minus because the gradient points uphill and we want downhill.

Learning rate. Too small and it crawls. Too large and it overshoots or diverges.

A feed forward network is layers of weighted sums and activations. Each layer: a = W times h plus b, then h = activation of a.

Loss choices. Regression uses a linear output with squared error. Multi class classification uses softmax with cross entropy. Cross entropy with a one hot target reduces to minus log of the probability given to the correct class.

Gradient of softmax plus cross entropy is simply prediction minus target. It is worth memorising because it collapses so cleanly.

## Module 4: backpropagation

The four lines that matter.

Sigmoid slope is a(1-a), where a is the output. Its maximum is 0.25 at a equal to 0.5.

Output delta is minus the residual times the slope: delta = -(target - out) times out times (1 - out).

Weight gradient is the delta times the activation on the other side of the wire.

Hidden delta is the sum over every path to the loss of the next delta times the weight on that path, all times the hidden unit's own slope.

Update is w minus eta times the gradient.

No weight changes until every gradient is computed, because all gradients must come from the same set of weights.

Worked numbers worth knowing cold. net_h1 0.3775, out_h1 0.5933. net_h2 0.3975, out_h2 0.5981. net_o1 1.1364, out_o1 0.7570. net_o2 1.1959, out_o2 0.7678. Total error 0.3037. Output delta 0.1374. Gradient for w5 0.0815. w5 goes 0.40 to 0.3593. Hidden delta 0.00895, gradient for w1 0.00045, w1 goes 0.15 to 0.1498.

## Module 5: optimisation and regularisation

Batch gradient descent does one update per epoch. SGD does one per example, so the gradient is an approximation and the path is noisy. Mini batch sits between them.

Momentum accumulates past updates, so it crosses shallow regions and can overshoot. Nesterov evaluates the gradient at the lookahead position.

Adagrad divides by the square root of the sum of all past squared gradients, so the rate decays monotonically. RMSProp replaces that sum with a moving average, which fixes the decay. Adam combines a momentum of gradients with a momentum of squared gradients, plus bias correction.

Bias is the average gap from the truth. Variance is the spread. High bias underfits, high variance overfits.

L2 adds lambda times the squared norm and shrinks weights smoothly. The deck covers L2 only.

Dropout is active in training only. It reduces co-adaptation. Inference runs the full network.

Activation derivatives. Sigmoid a(1-a). Tanh 1 minus a squared. ReLU 1 above zero, 0 below, and undefined at exactly zero so a subgradient is used.

## Module 6: convolution

Why convolutions exist. A dense layer on a 256 by 256 colour image gives about 196 million weights for 1000 units, and it loses the fact that neighbouring pixels belong together.

Convolution slides a small filter over the image, multiplying and adding at each position. The same filter is reused everywhere, which is both cheaper and sensible.

Output size = (input - filter + 2 times padding) / stride + 1, rounded down. Do the floor before adding one.

Padding to keep size the same at stride 1 is (filter - 1)/2.

Parameters of a convolution layer = (filter squared times input channels + 1) times number of filters.

FLOPs = output height times output width times output channels times twice kernel height times kernel width times input channels.

Receptive field R = previous R + (kernel - 1) times previous jump, and jump multiplies by stride. A dilation of d makes the effective kernel d times (kernel - 1) plus 1.

Pooling has no learnable parameters and never changes the channel count.

Types of convolution: normal, dilated, depthwise, depthwise separable, transpose, deformable. Depthwise separable splits spatial and channel work and is far cheaper: on the slide's own numbers, 70 parameters against 280.

Normalisation. Batch norm uses batch statistics in training and running averages at inference. It has learned scale and shift.

## Module 7: CNN backpropagation and cost

The forward pass is convolution, activation, pooling, repeated.

The backward pass. The filter gradient is the input convolved with the loss gradient, not the filter convolved with itself. That is the single most asked line.

Parameters are dominated by the fully connected layers. Compute is dominated by the convolution layers. Do not swap those two.

## Module 8: architectures

LeNet-5. 1990s. 32 by 32 grayscale in, 6 then 16 filters, then 120, 84, 10. Convolution plus average pooling for character recognition.

AlexNet. 2012. ReLU, dropout, two GPUs, 5 convolution plus 3 fully connected layers, about 60 million parameters.

VGGNet. 2014. Many stacked 3 by 3 filters, 16 to 19 layers, about 138 million parameters.

GoogLeNet. 2014. Inception modules with parallel 1 by 1, 3 by 3 and 5 by 5 paths. About 22 layers but only about 5 million parameters, because the 1 by 1 convolutions cut channels.

ResNet. 2015. Identity shortcut connections. 152 layers, 3.57 percent ensemble error, ILSVRC 2015 winner.

MobileNet. 2017. Depthwise separable convolution, built for mobile and embedded devices.

DenseNet. Concatenates feature maps rather than summing them, with transition layers between dense blocks.

SegNet. Encoder decoder for segmentation that unpool using stored pooling indices. No fully connected layers, which is why 134 million drops to 14.7 million.

## Module 9: recurrent networks

The state update. s = sigmoid(U times x + W times previous s + b). The recurrence is in W, not in V.

Output. y = O(V times s + c). The same U, V and W are reused at every time step.

BPTT sums the gradient over every time path. The chain rule makes the gradient a product of Jacobians.

Vanishing and exploding. The bound is (gamma times lambda) to the power of the gap. Gamma is at most 0.25 for sigmoid and at most 1 for tanh. Below one the gradient vanishes, above one it can explode.

Truncated BPTT limits how far back you look.

Limitations of plain RNN. Long range information is diluted, training is sequential and slow, and the fixed size state is a bottleneck.

## Module 10: LSTM, GRU, attention

The problem. An RNN overwrites one state each step, so early content becomes unreadable.

LSTM. Three gates. Forget gate decides how much of the old cell state survives. Input gate decides how much of the candidate is written. Output gate decides how much of the state is exposed.

The cell state is added, not multiplied. f times old s plus i times candidate. That addition is why the gradient survives long gaps.

GRU. Two gates. No separate cell state. The forget gate is replaced by one minus the update gate.

Attention. The decoder scores every encoder position, softmaxes the scores, and takes a weighted sum of the encoder states. The weights sum to one. It removes the fixed size bottleneck, and scores can be computed in parallel across positions.

## Module 11: generative models

Autoencoder. Compress to a code, reconstruct. Loss is mean squared reconstruction error. The code is a point, not a distribution, so a random code decodes to noise.

VAE. The encoder predicts a mean and a variance, so the code is a distribution. The objective is reconstruction plus a KL term that pulls the code towards the prior. The reparameterisation trick makes sampling differentiable.

GAN. Generator makes samples, discriminator judges them. The generator wants the discriminator to output high for fakes. Mode collapse is when the generator finds one output that fools the discriminator and stops exploring.

## Module 12: applications

Emotion classification, deepfake detection, medical image analysis, segmentation, multi weather restoration, underwater enhancement.

PSNR measures pixel level fidelity, higher is better. SSIM measures structure and tracks human judgement better. NIQE and BRISQUE are better when lower.

## The six numbers to check before you walk in

Output size formula with the floor. Parameter count with the plus one bias. FLOPs with the factor of two. Receptive field with the jump. Sigmoid slope a(1-a) with its 0.25 peak. The module 4 chain from net to delta to gradient to update.
