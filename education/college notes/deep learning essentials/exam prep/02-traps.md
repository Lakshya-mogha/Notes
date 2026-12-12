# Traps and near-misses

Written for MSQ, where the job is rejecting options rather than recalling the right one.

Each row gives the true statement on the left and the near-miss that usually sits next to it on the right. Cover one column and test yourself. If you can spot the near-miss, the MSQ is already won.

Read the stem twice before answering. Whether it wants the correct statements or the incorrect ones is the single most common way to lose a free question.

## Deep learning versus machine learning

| True | The near-miss that appears beside it |
|---|---|
| Deep learning learns the features itself from raw input | Deep learning needs handcrafted features like HOG or SIFT |
| Traditional machine learning needs a handcrafted feature step first | Machine learning learns features end to end |
| A single perceptron cannot solve XOR | A perceptron can solve XOR with the right learning rate |
| The sigmoid never outputs exactly 0 or 1 | The sigmoid outputs 0 or 1 for large negative or positive input |
| The McCulloch-Pitts neuron has a fixed threshold and no weights | The McCulloch-Pitts neuron learns its weights |

## Metrics

| True | The near-miss |
|---|---|
| Precision is TP over TP plus FP | Precision is TP over TP plus FN |
| Recall is TP over TP plus FN | Recall is TP over TP plus FP |
| MAE is less sensitive to outliers than MSE | MAE punishes large errors more than MSE |
| RMSE carries the same units as the target | RMSE is unitless |
| Specificity is TN over TN plus FP | Specificity is TP over TN plus FP |

## Loss and output pairs

| True | The near-miss |
|---|---|
| Regression uses a linear output with squared error | Regression uses a softmax output with cross entropy |
| Multi-class classification uses softmax with cross entropy | Multi-class uses a sigmoid with cross entropy |
| With a one hot target, cross entropy reduces to minus log of the correct class probability | Cross entropy sums over all classes even for a one hot target |
| The gradient of softmax plus cross entropy is prediction minus target | The gradient is the residual times the sigmoid slope |

## Gradient descent

| True | The near-miss |
|---|---|
| Batch gradient descent makes one update per epoch, over the whole set | Batch descent updates after every single example |
| SGD updates after one example and the gradient is an approximation | SGD computes the exact gradient every step |
| Mini-batch is faster than batch and less noisy than SGD | Mini-batch is noisier than SGD but faster than batch |
| The gradient points uphill, so the update subtracts it | The update adds the gradient to move downhill |
| A learning rate too large overshoots and can diverge | A learning rate too large converges faster but monotonically |

## Optimisers

| True | The near-miss |
|---|---|
| Adagrad accumulates all past squared gradients, so its rate decays monotonically | Adagrad uses a moving average of squared gradients |
| RMSProp uses a moving average of squared gradients and fixes Adagrad's decay | RMSProp sums all past squared gradients |
| Momentum accumulates past updates and can overshoot | Momentum always damps oscillation to nothing |
| Adam combines a momentum of gradients with a momentum of squared gradients | Adam combines two learning rates |
| Adam's first moment uses beta 1 for bias correction | Adam's first moment uses beta 2 for bias correction |
| Nesterov looks at the gradient ahead at the anticipated position | Nesterov looks at the gradient behind at the previous position |

## Activation functions

| True | The near-miss |
|---|---|
| Sigmoid outputs between 0 and 1 and is not zero centred | Sigmoid outputs between minus 1 and 1 |
| Tanh outputs between minus 1 and 1 and is zero centred | Tanh outputs between 0 and 1 |
| The sigmoid derivative peaks at 0.25 | The sigmoid derivative peaks at 1 |
| Tanh derivative is 1 minus the square of its output | Tanh derivative is the output times one minus the output |
| ReLU is not differentiable at exactly zero, so a subgradient is used | ReLU has a well defined derivative everywhere |
| Leaky ReLU has a small slope below zero | Leaky ReLU is flat below zero, like ReLU |

## Regularisation and capacity

| True | The near-miss |
|---|---|
| L2 shrinks weights smoothly towards zero but rarely to exactly zero | L2 produces exactly zero weights |
| L1 pushes small weights to exactly zero | L1 only shrinks weights smoothly |
| High bias underfits | High bias overfits |
| High variance overfits | High variance underfits |
| Dropout is active only during training and is off at inference | Dropout is applied at inference to average over sub-networks |
| Dropout scales the surviving units by one over the keep probability during training | Dropout scales units up at inference instead |

## Convolution

| True | The near-miss |
|---|---|
| Output size falls as the kernel grows, with stride and padding fixed | Output size rises as the kernel grows |
| Padding of K minus 1 over 2 keeps the size the same when the stride is 1 | Any padding keeps the size the same at any stride |
| Parameter count of a conv layer does not depend on the input image size | Conv parameters grow with the input resolution |
| Parameter count is kernel squared times input channels plus one, all times filters | Parameter count is kernel squared times filters only |
| Pooling has no learnable parameters but still costs compute | Pooling has learned weights |
| Depthwise separable convolution is far cheaper than standard convolution | Depthwise separable convolution is more expensive but more accurate |
| Transpose convolution upsamples, it is not a true mathematical inverse | Transpose convolution exactly inverts a convolution |
| Zero padding introduces dark borders, replicate padding extends the edge pixels | Zero padding and replicate padding produce the same border |
| Receptive field grows with kernel size and with stride | Receptive field depends only on the number of layers |

## CNN parameters versus compute

| True | The near-miss |
|---|---|
| Parameters are dominated by the fully connected layers | Parameters are dominated by the convolution layers |
| Compute is dominated by the convolution layers | Compute is dominated by the fully connected layers |
| The filter gradient is the input convolved with the loss gradient | The filter gradient is the filter convolved with itself |
| A convolution layer's parameters are independent of the spatial size | Flattening the image changes the conv parameter count |

## Architectures

| True | The near-miss |
|---|---|
| LeNet-5 has 6 then 16 filters, then 120, 84 and 10 | LeNet-5 starts with 32 filters |
| AlexNet introduced ReLU, dropout and two GPU training, at about 60 million parameters | AlexNet introduced batch normalisation |
| VGGNet stacks many 3 by 3 filters, about 138 million parameters | VGGNet uses large 11 by 11 filters throughout |
| GoogLeNet uses parallel inception paths and is the smallest here at about 5 million parameters | GoogLeNet is the largest because inception adds branches |
| The 1 by 1 convolutions in GoogLeNet exist to reduce channel count | The 1 by 1 convolutions enlarge the receptive field |
| ResNet's key idea is the identity shortcut | ResNet's key idea is dropout |
| MobileNet's key idea is depthwise separable convolution for mobile devices | MobileNet's key idea is depth |
| DenseNet concatenates feature maps and uses transition layers to shrink channels | DenseNet sums feature maps like ResNet |
| SegNet is an encoder decoder that unpool using stored indices | SegNet learns its upsampling weights from scratch |
| SegNet has no fully connected layers, which is why its parameters collapse | SegNet is parameter heavy because of its decoder |

## Sequence models

| True | The near-miss |
|---|---|
| The recurrence is in the state term W s of the previous step | The recurrence is in the output matrix V |
| The same U, W and V are reused at every time step | A new set of weights is learned per time step |
| BPTT is backpropagation plus a sum over every time path | BPTT is ordinary backpropagation applied at the last step only |
| Vanishing gradients come from a product of Jacobians with norm below one | Vanishing gradients come from too small a learning rate |
| Gamma is at most 0.25 for sigmoid and at most 1 for tanh | Gamma can exceed 1 for the sigmoid |
| If gamma times lambda exceeds one the gradient can explode | If gamma times lambda exceeds one the gradient always vanishes |
| Feeding all previous inputs at every step makes the network length sensitive | Feeding all previous inputs is equivalent to carrying a state |

## LSTM, GRU and attention

| True | The near-miss |
|---|---|
| LSTM has three gates, GRU has two | LSTM has two gates, GRU has three |
| The GRU has no separate cell state | The GRU keeps a cell state and a hidden state |
| The GRU ties forget to one minus the update gate | The GRU keeps an independent forget gate |
| The forget gate scales the old cell state | The forget gate scales the candidate |
| The input gate scales the candidate | The input gate scales the old cell state |
| The cell state is added, not multiplied, which is what preserves the gradient | The cell state is multiplied at every step |
| The GRU gate inputs are s of the previous step | The GRU gate inputs are h of the previous step |
| Attention weights are a softmax, so they sum to one | Attention weights are raw scores and need not sum to one |
| Attention removes the fixed size bottleneck of the encoder decoder | Attention increases the number of parameters in the encoder |
| Attention scores can be computed in parallel across positions | Encoder hidden states can be computed in parallel |

## Generative models

| True | The near-miss |
|---|---|
| An autoencoder learns a deterministic code, not a distribution | An autoencoder learns a probability distribution over the code |
| A VAE predicts a mean and a variance, not a point | A VAE predicts only the mean |
| The reparameterisation trick makes sampling differentiable | The reparameterisation trick removes the KL term |
| Without the KL term the VAE encoder collapses to near point distributions | Without the KL term the VAE cannot reconstruct |
| GAN failure mode is mode collapse | GAN failure mode is vanishing gradients in the encoder |
| The discriminator is updated more often than the generator, with the other frozen | Both networks update in the same backward pass |
| Pix2pix needs paired images | Pix2pix works unpaired |
| CycleGAN adds a cycle consistency loss so the two generators invert each other | CycleGAN adds a reconstruction loss on the latent code |

## Metrics for images and applications

| True | The near-miss |
|---|---|
| Higher PSNR is better | Lower PSNR is better |
| Lower NIQE and BRISQUE are better | Higher NIQE and BRISQUE are better |
| PSNR is pixel level fidelity | PSNR tracks human judgement better than SSIM |
| SSIM is structural and tracks human judgement better | SSIM is a pure pixel difference |
| Deepfake detection is binary classification in implementation | Deepfake detection is a regression task |
| Segmentation is scored with precision, recall and F measure | Segmentation is scored with PSNR |

## Where the slides contradict themselves

Six places where the deck says two different things. Answer the standard version, and if the question quotes the slide then quote it back.

The Adam slide prints 1 minus beta 2 in the bias correction for m hat. The standard correction for the first moment uses beta 1.

The LSTM slide prints f sub t in the last line where the diagram needs o sub t.

The overview slide prints the starting error as 0.298371109 while the error slide prints 0.3037 for the same inputs. Use 0.3037.

The worked chain prints 0.00045 for the gradient of w1 while the next slide prints 0.00043 for the same product. Use 0.00045, it is the product of the printed factors.

The backward pass slide writes net o1 with w6 where the diagram and the arithmetic both need w7.

The RNN slide writes s sub i equals O of V s sub i plus c, which is a typo for y sub i.

AlexNet is called an 8 layer net of 5 convolution and 3 fully connected layers on the motivation slide, then described as 2 fully connected layers and a softmax on the architecture slide. Quote 5 convolution plus 3 fully connected.

LeNet-5 is called a 5 layer architecture in the summary, but its table has seven learned layers. Say five convolution and subsampling stages, then two dense.

GoogLeNet is described as about 22 layers. Do not say 22 convolution layers, because the inception modules are counted as single units.
