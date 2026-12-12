# Lesson 7: models that generate, and what deep learning is used for

## Watch first, then read this

CodeEmporium, Variational autoencoders explained: https://www.youtube.com/watch?v=fcvYpzHmhvA

Luis Serrano, A friendly introduction to GANs: https://www.youtube.com/watch?v=8L11aMN5KY8

The question bank contains no questions from this module, so these two are the whole allowance. Do not spend more time here.

The 200 question bank has no questions from either module, so read this last.

## What you need from before

You need the idea that a network is a stack of layers trained by gradient descent on a loss. Nothing else, because generative models are the same machinery pointed at a different target.

## Two jobs, not one

Every model so far answers a question about a boundary. Give it a picture and it says cat or dog. That is a **discriminative model**: it learns the line separating the classes and never learns what a cat looks like.

A **generative model** learns how the data was produced, meaning the distribution over all possible images, and once it has that it can draw a new cat that was never in the training set. The boundary comes almost free if you have the distribution. The reverse is not true.

Segmentation is discriminative. Making new pixels is generative.

## Autoencoders

An **autoencoder** is two networks in a row. The **encoder** takes the input x and squeezes it to a small vector h. The **decoder** takes h and tries to rebuild x, and its attempt is written x hat. Nothing labels the data, because the target is the input itself.

The squeeze is the whole trick. If h were as wide as x the network would learn to copy and learn nothing, so h is made narrower, and that narrow point is the **bottleneck**. What survives the squeeze is a compact description, which for faces holds pose and expression rather than per pixel noise, and that is why the code counts as useful features.

The loss is the average squared distance between input and output:

$$\min_{W,W^{*},b,c}\ \frac{1}{m}\sum_{i=1}^{m}\lVert \hat{x}_i - x_i \rVert^{2}$$

x i is one training example, a vector of n numbers. x hat i is its reconstruction. m is how many examples there are. W and b are the encoder weights and bias, W star and c are the decoder's. The double bars mean squared length, so this is mean squared error.

A micro example. Suppose one input is three numbers, 2, 0 and minus 1. The decoder outputs 1.8, 0.2 and minus 1.4. The three errors are 0.2, minus 0.2 and 0.4. Squaring gives 0.04, 0.04 and 0.16, which sum to 0.24. Divide by m equal to 3 and the loss is 0.08.

This model reconstructs well and generates badly. Ask for a new sample and you must pick an h, but nothing said which values are legal, and most points decode to grey mush.

## Variational autoencoders

The **variational autoencoder** fixes that. Instead of mapping x to one point, the encoder maps x to a distribution: a mean mu and a variance sigma squared. The code is a cloud rather than a dot, and overlapping clouds fill the gaps, so a sample decodes sensibly.

The catch is that you cannot backpropagate through a random draw. A sample is a random event with no slope, so the encoder never learns. The **reparameterisation trick** moves the randomness outside:

$$z = \mu + \sigma \odot \varepsilon$$

You draw a fixed noise vector epsilon from a standard normal, multiply it by the predicted standard deviation sigma, and add the mean mu. Now the randomness sits in epsilon, which needs no gradient, and z is differentiable in mu and sigma.

The objective is two terms pulling opposite ways:

$$\max_{\theta,\phi}\ \mathbb{E}_{z\sim Q_\theta(z|X)}\big[\log P_\phi(X|z)\big] - \mathrm{KL}\big[Q_\theta(z|X)\,\|\,P_\phi(z)\big]$$

Theta are the encoder parameters, phi the decoder's. Q theta is the encoder's distribution over codes given X, and P phi is the decoder's distribution over X given a code. The first term is **reconstruction**: it rewards the decoder for rebuilding the input from a sampled code, so the code must carry real information. The second is the **KL** term: it measures how far the encoder's cloud sits from a standard normal, and penalises clouds that drift away or shrink to a point. Without it the encoder cheats, giving every input its own tiny private cloud, which is a plain autoencoder again. In words, one term says be informative, the other says stay in a shared region you can sample from.

## GANs

A **generative adversarial network** drops the encoder. It has a **generator** that turns noise z into a fake sample, and a **discriminator** that scores how likely a sample is real. The generator never compares pixels to a target. Its only feedback is whether it fooled the discriminator, which is what lets it produce sharp images instead of blurred averages.

Training is a game rather than a descent because the surface moves. Each network is trained on the other's failure, so every improvement in the discriminator changes the problem the generator faces.

$$\min_{G}\max_{D}\ \mathbb{E}_{x\sim p_{data}(x)}\log D(x) + \mathbb{E}_{z\sim p(z)}\log\big[1 - D(G(z))\big]$$

G is the generator, D the discriminator. x is a real sample from the data distribution p data. z is noise from a simple prior p of z, usually a normal. D returns a number between 0 and 1, its belief that the input is real. D wants D of x near 1 and D of G of z near 0. G wants D of its own fakes near 1.

The known failure is **mode collapse**. The generator finds one output that reliably fools the current discriminator, and since that is all it is paid for, it stops trying and emits the same thing forever. The discriminator learns to reject it, the generator jumps to a different single trick, and training circles instead of covering the data.

## Applications, one paragraph each

**Emotion classification** assigns a face to a category such as happiness or surprise. LEARNet compresses a clip into one **dynamic image**, a single RGB picture carrying both appearance and motion, and reaches 80.62 on CASME-I.

**Deepfake detection** decides whether a video was synthesised. MTD-Net uses **central difference convolution**, which contrasts each pixel with its neighbours to expose texture that synthesis gets wrong. It reports accuracy within one algorithm and AUC across algorithms, since generalising is the hard case.

**Medical imaging** pairs a super resolution network with a diagnosis network and links them by diagnosis guided attention, so the upscaler preserves clinically important regions.

**Segmentation** labels every pixel. The moving object case averages frames into a background image, then feeds frame and background patch by patch to a CNN trained with cross entropy.

**Image restoration** removes weather. The multi weather model translates a degraded image into haze, rain and snow domains, aligns them, and merges them into one clean output.

**Enhancement** corrects colour and visibility, as underwater images lose red to absorption. The twin adversarial method runs a forward enhancement loop and a backward degradation loop, each with its own discriminator.

**PSNR** is pixel fidelity: ten times the log base ten of the maximum pixel value squared over the mean squared error. **SSIM** is structure: it compares local means, variances and covariance, and returns 1 for identical. PSNR can be high while the image looks wrong because it averages error over pixels without caring where the error sits. Blur a sharp edge across a smooth sky and the squared error stays small while the structure is gone.

## Check yourself, answers below

1. What does a discriminative model learn that a generative model does not?
2. Why must the bottleneck be narrower than the input?
3. Why does a plain autoencoder fail at generation?
4. Why is the reparameterisation trick needed?
5. What is mode collapse?

Answers.

1. A boundary between classes. It never learns the input distribution, so it cannot sample.
2. Otherwise it learns the identity map and compresses nothing.
3. It learns no distribution over codes, so a random code decodes to noise.
4. Sampling is random and blocks the gradient. Writing z as mu plus sigma times epsilon leaves it differentiable.
5. The generator settles on one output that fools the discriminator and stops covering the data.
