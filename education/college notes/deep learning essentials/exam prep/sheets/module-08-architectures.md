# Module 8: CNN state of the art architectures

## What this module is about

Eight architectures trace the move from a small recogniser to very deep, very efficient networks. Each answers a weakness of the one before, and the exam asks you to name it.

## Watch this, one short video

**rupert ai, ResNet (actually) explained in under 10 minutes.** https://www.youtube.com/watch?v=o_3mboe1jYI

The skip connection and why depth stopped hurting. That single idea is most of this module's examinable content.

**Vizuara, ResNet, vanishing gradients and skip connections.** https://www.youtube.com/watch?v=OE3XNTBy0hA

The same idea with more on the gradient argument and implementation detail.

No short video for LeNet, VGG, GoogLeNet, MobileNet, DenseNet or SegNet was good enough to include. The table on this sheet is faster than any of them.

## Definitions you must be able to state
- **Inception module**: parallel 1x1, 3x3 and 5x5 paths in one block, so a layer sees several scales.
- **Auxiliary classifier**: an extra classification head added twice in GoogLeNet to fight vanishing gradients.
- **Residual connection**: a shortcut adding block input to block output, so the stack learns a residual.
- **Depth-wise separable convolution**: a per-channel filter then a 1x1 point-wise mix, core of MobileNet.
- **Dense connectivity**: every layer receives the maps of all earlier layers in its block.
- **Transition layer**: the layer between dense blocks, changing feature map size by convolution and pooling.
- **Growth rate**: new feature maps added per dense layer, written k.
- **Pooling indices**: argmax locations from encoder pooling, reused by the SegNet decoder.
- **Top-5 error**: percentage of times the true label is outside the top five predictions.

## Formulas

The module derives no new algebra, so write its sizes as arithmetic.

LeNet-5 first layer, filter 5, stride 1, no padding:

$$ 32 - 5 + 1 = 28 $$

Here 32 is the input side, 5 the filter side, and 28 the output side.

LeNet-5 pooling, stride 2:

$$ \frac{28}{2} = 14 $$

Here 28 is the input side, 2 the stride, and 14 the output side.

AlexNet first layer, filter 11, stride 4:

$$ \frac{227 - 11}{4} + 1 = 55 $$

Here 227 is the input side, 11 the filter side, 4 the stride, and 55 the output side.

## Worked numbers from the slides

Copied exactly. Where a slide shows only an image, this sheet says so.

LeNet-5, pages 7 to 20, input 32x32x1 grayscale:

| Stage | Filter | Maps | Stride | Output |
|---|---|---|---|---|
| C1 conv | 5x5 | 6 | 1 | 28x28x6 |
| S2 average pool | 2x2 | 6 | 2 | 14x14x6 |
| C3 conv | 5x5 | 16 | 1 | 10x10x16 |
| S4 average pool | 2x2 | 16 | 2 | 5x5x16 |
| C5 conv | 5x5 | 120 | 1 | 1x1x120 |
| F6 dense | - | 84 | - | 84 |
| Output | - | 10 | - | 10 |

Only 10 of the 16 C3 maps connect to the six below, to break symmetry while keeping connections manageable. All 400 S4 nodes reach each C5 unit. Page 20 gives row 2 as 16 maps at 14x14, contradicting page 9. Trust page 9. No parameter total is printed.

AlexNet, pages 24 to 33, input 227x227x3:

| Stage | Filter | Filters | Stride | Output |
|---|---|---|---|---|
| Conv1 | 11x11 | 96 | 4 | 55x55x96 |
| Max pool 1 | 3x3 | - | 2 | 27x27x96 |
| Conv2 | 5x5 | 256 | 1 | 27x27x256 |
| Max pool 2 | 3x3 | - | 2 | 13x13x256 |
| Conv3 | 3x3 | 384 | 1 | 13x13x384 |
| Conv4 | 3x3 | 384 | 1 | 13x13x384 |
| Conv5 | 3x3 | 256 | 1 | 13x13x256 |
| Max pool 3 | 3x3 | - | 2 | 6x6x256 |

Padding is 2 on Conv2 and 1 on Conv3 to Conv5. Dropout rate 0.5. 60 million parameters, SGD at batch 128 for about 90 cycles over 1.2 million images, five to six days on two NVIDIA GTX 580 3GB GPUs.

VGGNet, pages 43 and 44. Variants A to E give 133, 133, 134, 138 and 144 million parameters. The limitation slide quotes about 138 million, mostly in fully connected layers, and about 500 MB.

GoogLeNet, pages 47 and 50. About 22 layers, about 5 million parameters, Inception running 1x1, 3x3 and 5x5 in parallel, and two auxiliary classifiers.

ResNet, page 58. Up to 152 layers, 8 times deeper than VGG but of lower complexity. An ensemble reaches 3.57% error and won ILSVRC 2015.

MobileNet, pages 70 to 77. Depth-wise separable filters for mobile and embedded vision. Charts on pages 76 and 77 are images with no readable figures.

DenseNet, pages 90 to 96. CIFAR: 50,000 train, 10,000 test, 5,000 validation. SVHN: 73,257 train plus 531,131 extra, 26,032 test, 6,000 validation, at 32x32 colour. ImageNet: 224x224 colour, 1.2 million train, 50,000 validation, 1,000 classes. Batch 64 on CIFAR and SVHN, batch 256 on ImageNet. Dropout 0.2 after every convolution except the first. Error tables on pages 94 to 96 are images.

SegNet, pages 102 to 109. Encoder topologically identical to the 13 convolution layers of VGG16. Dropping fully connected layers cuts encoder parameters from 134 to 14.7 million. CamVid: 367 training and 233 testing RGB images at 360x480, 11 classes. Metrics: global accuracy, class average accuracy, mean intersection over union.

## Comparisons and traps

| Architecture | Year | Key innovation | The one fact most likely to be asked |
|---|---|---|---|
| LeNet-5 | 1990s | Convolution plus average pooling for character recognition | 32x32 in, 6 then 16 filters, 120 then 84 then 10 out |
| AlexNet | 2012 | ReLU, dropout, two GPU training on full ImageNet | 60 million parameters, 5 convolution plus 3 dense |
| VGGNet | 2014 | Many stacked 3x3 filters, uniform design | 16 to 19 layers, about 138 million parameters |
| GoogLeNet | 2014 | Inception with parallel 1x1, 3x3 and 5x5 paths | about 22 layers but only about 5 million parameters |
| ResNet | 2015 | Residual shortcuts | 152 layers, 3.57% ensemble error, ILSVRC 2015 winner |
| MobileNet | 2017 | Depth-wise separable convolution | built for mobile and embedded devices |
| DenseNet | not given | Dense connectivity, feature reuse | transition layers sit between dense blocks |
| SegNet | not given | Encoder decoder on stored pooling indices | encoder is 13 VGG16 conv layers, 134 to 14.7 million |

AlexNet contradicts itself. The motivation slide calls it an 8-layer net of 5 convolution and 3 fully connected layers, while the architecture bullet lists 2 fully connected and 1 softmax. Quote the motivation count, not the bullet.

SegNet drops all fully connected layers, so its count collapses. DenseNet concatenates rather than sums, so channels grow with depth.

Do not quote a parameter total for LeNet-5, ResNet, MobileNet or DenseNet from these slides.

## Ten likely closed-book questions

1. What layer sequence does LeNet-5 use?
Answer: conv, average pool, conv, average pool, conv, two dense, softmax. Reason: pages 7 to 19 walk it.

2. Why does LeNet-5 connect only 10 of 16 maps in C3?
Answer: to break symmetry while keeping connections manageable. Reason: page 10 says so.

3. Name the three things that let AlexNet win in 2012.
Answer: ReLU, dropout with augmentation, two GPU training. Reason: the motivation slide lists them.

4. How many parameters does AlexNet have?
Answer: 60 million. Reason: page 33 states it.

5. What does VGGNet replace large filters with?
Answer: stacked 3x3 filters, raising nonlinearity and cutting parameters. Reason: the stated motivation.

6. Why does GoogLeNet use 1x1 convolutions?
Answer: to cut channels before larger filters, reducing compute. Reason: that is its stated purpose.

7. What problem do the auxiliary classifiers solve?
Answer: vanishing gradients. Reason: page 52 says so.

8. State the ResNet result the slides quote.
Answer: 152 layers, 3.57% ensemble error, first place at ILSVRC 2015. Reason: page 58 gives both.

9. What makes MobileNet cheap?
Answer: depth-wise separable filters as its core layer. Reason: the only claim made for it.

10. How does SegNet up-sample?
Answer: it reuses max pooling indices from the encoder. Reason: page 102 names them.

## If you only remember five things

1. LeNet-5 set the template, convolution then pooling then dense, on 32x32 digits.
2. AlexNet made depth work at scale with ReLU, dropout and GPUs, at 60 million parameters.
3. VGGNet bought depth with uniform 3x3 stacks at about 138 million parameters.
4. GoogLeNet bought depth with parallel multi-scale paths for about 5 million.
5. ResNet added shortcuts, MobileNet factored convolutions, DenseNet reused features, SegNet reused indices.
