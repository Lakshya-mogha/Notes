# Lesson 5: why the famous architectures exist

## Watch first, then read this

ResNet explained in under 10 minutes: https://www.youtube.com/watch?v=o_3mboe1jYI

That covers the one idea in this lesson worth a video. The rest of the architectures are rows in a table, and reading is faster than watching.

## What you need from before

You can pass an image through a convolution, read the size of the map it returns, and push the error back for a gradient on every filter. What you have not seen is why anyone stacks those pieces in that order.

## The story in one paragraph

A small network reading handwritten digits in the 1990s proved the recipe of convolution, pooling and a dense head, but only on small clean datasets. AlexNet aimed it at 1.2 million images and added what let a deeper net survive. VGG reached 19 layers with uniform 3x3 filters at about 138 million parameters. GoogLeNet got the same depth for about 5 million by squeezing channels first. ResNet found extra layers made training error worse, and let a block do nothing. MobileNet factored the convolution, DenseNet changed what a connection carries, SegNet asked for a label per pixel.

## LeNet-5

Problem: recognising characters from a 32x32 grayscale image in the 1990s. No depth was needed, only a trainable network that reused one small filter across the image.

Idea: alternate convolution with average pooling so the map shrinks as maps multiply, then finish dense with a softmax.

Numbers: 5x5 at stride 1 takes 32x32x1 to 28x28x6, since 32 - 5 + 1 = 28. Average pooling at 2x2 stride 2 gives 14x14x6, since 28 / 2 = 14. A second 5x5 with 16 maps gives 10x10x16, pooling gives 5x5x16, a 5x5 with 120 maps gives 1x1x120, then 84 dense units and 10 outputs. Only 10 of the 16 maps connect to the six below, to break symmetry, and all 400 nodes below reach every unit above. Activations are tanh, and no parameter total is printed.

Remember: conv, average pool, conv, average pool, conv, two dense layers, softmax, on a 32x32 input.

## AlexNet

Problem: LeNet could not scale. Datasets, models and hardware were all too small for high resolution images.

Idea: keep the recipe, go eight layers deep on full ImageNet, and make it trainable. ReLU replaces saturating tanh, dropout holds back the dense layers, and the model splits across two GPUs.

Numbers: 227x227x3 in, 11x11 at stride 4 gives 55x55x96, since 227 - 11 over 4 plus 1 is 55. Then 5x5 with 256 maps, three 3x3 layers of 384, 384 and 256 maps, dropout at rate 0.5. 60 million parameters, SGD at batch 128 for roughly 90 cycles over 1.2 million images, five to six days on two NVIDIA GTX 580 3GB GPUs.

Remember: 60 million parameters, 5 convolution plus 3 fully connected layers, ReLU, dropout and two GPUs, in 2012.

## VGGNet

Problem: AlexNet was irregular, mixing filter sizes, and its large filters spent parameters on coarse detail.

Idea: replace every large filter with a stack of 3x3 filters. Two 3x3 layers see as far as one 5x5 but pass through two nonlinearities and hold fewer weights, so the same reach costs less and learns more.

Numbers: variants A to E carry 133, 133, 134, 138 and 144 million parameters, and the limitation slide quotes about 138 million, mostly in the fully connected layers, at roughly 500 MB. Depth runs from 16 to 19 layers.

Remember: about 138 million parameters from uniform 3x3 stacks, mostly in the dense layers rather than the convolutions.

## GoogLeNet

Problem: VGG bought accuracy with 138 million parameters and half a gigabyte, and doing more of the same worsens both.

Idea: an **Inception module** runs 1x1, 3x3 and 5x5 paths in parallel so one block sees several scales, with a 1x1 convolution before the expensive filters to perform **dimensionality reduction**. Two **auxiliary classifiers** sit in the middle to fight vanishing gradients.

Numbers: about 22 layers, about 5 million parameters, and top-5 error as the metric, meaning the true label was not among the five best guesses.

Remember: the 1x1 convolutions cut channels rather than add depth, and more layers do not require more parameters.

## ResNet

Problem: depth stopped helping. Past a point the training error rose, not from overfitting but because a deep stack could not learn to pass its input through unchanged.

Idea: a **residual connection**, or shortcut, adds a block's input to its output, so the block only learns the difference. If nothing is best the weights go to zero and the shortcut carries the signal, so extra layers cannot hurt.

Numbers: up to 152 layers, 8 times deeper than VGG but of lower complexity, and an ensemble reaching 3.57% error, first place at ILSVRC 2015. No parameter total is printed.

Remember: the shortcut adds the identity, and it fixes a training failure before it improves accuracy.

## MobileNet

Problem: none of the above fits a phone. The target was mobile and embedded vision, where memory and battery set the limit.

Idea: **depthwise separable convolution** splits one convolution into two cheaper ones. A per channel filter looks at each input map alone, then a 1x1 pointwise convolution mixes the results across channels. The first learns patterns, the second combinations, and together they cost far less.

Numbers: none are given for parameters or error. The slides state only that depthwise separable filters are its core layer, that it targets mobile and embedded vision, and that width multiplier and resolution are its two knobs.

Remember: separable means depthwise first, then a 1x1 pointwise layer that does the mixing.

## DenseNet

Problem: ResNet adds a block's input to its output, so early information can be overwritten and features get recomputed.

Idea: **dense connectivity**. Each layer receives the maps of every earlier layer in its block, so a block concatenates rather than sums. Nothing is overwritten, and a late layer can read raw early features. A **transition layer** between blocks shrinks the maps, and the **growth rate** k sets how many new maps each layer adds.

Numbers: three dense blocks. CIFAR: 50,000 training, 10,000 test, 5,000 validation. SVHN: 73,257 training plus 531,131 extra, 26,032 test, 6,000 validation at 32x32 colour. ImageNet: 224x224, 1.2 million training, 50,000 validation, 1,000 classes. Batch 64 on CIFAR and SVHN, 256 on ImageNet, dropout 0.2 after every convolution but the first. No year or parameter total is given.

Remember: concatenation, not addition, and transition layers sit between dense blocks.

## SegNet

Problem: every network so far returns one label per image, but a road scene needs one per pixel, and pooling threw that detail away.

Idea: an encoder decoder. The encoder is a classifier's convolution stack, and the decoder mirrors it but refuses to invent an upsampling rule. It reuses the **pooling indices** from max pooling, returning each value to the pixel that won, giving a sparse map that a filter bank then densifies.

Numbers: the encoder equals the 13 convolution layers of VGG16, with no fully connected layers, cutting encoder parameters from 134 to 14.7 million. CamVid: 367 training and 233 testing RGB images at 360x480, 11 classes. No year is given.

Remember: the decoder stores indices rather than weights, and the parameter collapse comes from deleting the dense layers.

## The two facts that get confused

### Depth versus width

**Depth** is the number of layers a signal passes through, and **width** is how many channels each layer holds. GoogLeNet's motivation slide calls them the two ways to enlarge a network, and warns both raise parameter count and compute. The trap is assuming deeper means bigger. ResNet is 8 times deeper than VGG yet of lower complexity, because a shortcut adds a connection, not a filter, and Inception widens into parallel paths at about 5 million parameters.

### Parameters versus compute

**Parameters** are the numbers stored in the model. **Compute** is the arithmetic spent pushing one image through it. AlexNet's 60 million and VGG's 138 million are storage facts, and VGG's sit mostly in the fully connected layers, which is why the file is about 500 MB. SegNet deletes those layers and falls from 134 to 14.7 million, a parameter story rather than a speed story. MobileNet changes the arithmetic instead, since a depthwise separable layer does fewer multiplications per output.

## Check yourself, answers below

1. A 5x5 filter at stride 1, no padding, on a 32x32 input. What comes out, and which arithmetic proves it?
2. VGG uses 3x3 filters instead of AlexNet's 11x11 and 5x5. Why is that cheaper at the same reach?
3. GoogLeNet reaches VGG's depth for about 5 million parameters instead of 138 million. What does the 1x1 convolution do?
4. What does a ResNet block learn instead of the full mapping?
5. DenseNet and ResNet both connect layers. Which operation differs, and what does that change?
6. SegNet goes from 134 to 14.7 million encoder parameters. What was removed, and how does the decoder recover detail?

Answers.

1. 28x28, from 32 - 5 + 1 = 28. With six filters it is 28x28x6.
2. Two stacked 3x3 layers reach as far as one 5x5 with fewer weights and two nonlinearities, so each parameter does more work.
3. It shrinks the channel count before the 3x3 and 5x5 filters run.
4. The residual, the difference between a block's output and its input. If the identity is best the weights go to zero and the shortcut carries the signal, so a deeper stack cannot be worse.
5. Concatenation instead of addition. Every earlier map stays available in full rather than blended into one.
6. The fully connected layers were removed, keeping higher resolution maps at the deepest encoder output. The decoder upsamples with stored max pooling indices, then a filter bank densifies the result.
