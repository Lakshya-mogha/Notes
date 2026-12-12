# Module 11: Generative models

## What this module is about

Discriminative models learn boundaries that separate classes. Generative models learn the data distribution P(x) so they can create new samples resembling the training data.

## Watch this, one short video

**CodeEmporium, Variational autoencoders, explained.** https://www.youtube.com/watch?v=fcvYpzHmhvA

The encoder as a distribution rather than a point, and where the KL term comes from. That distinction is the whole multiple-correct surface in this module.

**Luis Serrano, A friendly introduction to GANs.** https://www.youtube.com/watch?v=8L11aMN5KY8

Generator and discriminator as a game, with no maths you have to survive. Watch only if the minimax formula in the sheet reads as noise.

## Definitions you must be able to state

- **Generative model**: a model that learns P(x) and can therefore generate new samples from it.
- **Autoencoder**: an encoder decoder model that compresses input x into a hidden representation h and reconstructs x hat from h.
- **Under complete autoencoder**: an autoencoder whose hidden dimension is smaller than the input dimension, acting as a non linear PCA.
- **Over complete autoencoder**: an autoencoder whose hidden dimension is at least the input dimension, so it can learn a trivial copy map.
- **Mode collapse**: a GAN failure where the generator emits repetitive outputs and misses the diversity of the real data.
- **Conditional GAN**: a GAN that receives extra information y, such as a class label, in both generator and discriminator.
- **Cycle consistency loss**: a loss requiring that translating to the other domain and back returns to the start.

## Formulas

Encoder and decoder:

$$h = g(Wx_i + b), \qquad \hat{x}_i = f(W^{*}h + c)$$

$W$ and $W^{*}$ are the encoder and decoder weights, $b$ and $c$ their biases, $g$ and $f$ activation functions, $x_i$ the input and $\hat{x}_i$ the reconstruction.

Reconstruction loss:

$$\min_{W,W^{*},b,c}\ \frac{1}{m}\sum_{i=1}^{m}\lVert \hat{x}_i - x_i \rVert^{2}$$

$m$ is the number of training instances and each $x_i$ lies in $\mathbb{R}^n$, so this is mean squared error.

VAE objective, as the slides state it:

$$\max_{\theta,\phi}\ \mathbb{E}_{z\sim Q_\theta(z|X)}\big[\log P_\phi(X|z)\big] - \mathrm{KL}\big[Q_\theta(z|X)\,\|\,P_\phi(z)\big]$$

$\theta$ are encoder parameters, $\phi$ are decoder parameters, $Q_\theta(z|X)$ is the encoder distribution over latent z, $P_\phi(X|z)$ is the decoder distribution over X, and the KL term compares the posterior with the prior $P(z)=\mathcal{N}(0,I)$. The first term minus the KL is the ELBO, a lower bound on the log likelihood.

$$\mathrm{KL}\big[\mathcal{N}(\mu(X),\Sigma(X))\,\|\,\mathcal{N}(0,I)\big] = \frac{1}{2}\Big[\mathrm{tr}\,\Sigma(X) + \mu(X)^{T}\mu(X) - k - \log\det\Sigma(X)\Big]$$

$\mu(X)$ and $\Sigma(X)$ are the encoder's predicted mean and covariance, $k$ is the latent dimensionality, and the result is a scalar.

Reparameterization:

$$z = \mu + \Sigma \ast \varepsilon, \qquad \varepsilon \sim \mathcal{N}(0,I)$$

$\mu$ and $\Sigma$ come from the encoder and $\varepsilon$ is the injected noise holding all the randomness, which keeps the network differentiable.

GAN minimax objective:

$$\min_{G}\max_{D}\ \mathbb{E}_{x\sim p_{data}(x)}\log D(x) + \mathbb{E}_{z\sim p(z)}\log\big[1 - D(G(z))\big]$$

$G$ is the generator with parameters $\theta_g$, $D$ the discriminator with parameters $\theta_d$, $x$ a real sample from $p_{data}$, $z$ noise from the prior, and $D$ returns a score between 0 and 1.

CycleGAN objective:

$$\arg\min_{G,F}\max_{D_X,D_Y}\ L_{GAN}(G,D_Y,X,Y) + L_{GAN}(F,D_X,Y,X) + \lambda L_{cyc}(G,F)$$

$G$ maps $X$ to $Y$ and $F$ maps $Y$ to $X$, $D_Y$ and $D_X$ are their discriminators, $L_{cyc}$ holds the two cycle terms and $\lambda$ weights it.

## Worked numbers from the slides

The slides compute no numeric example for these losses. The only quantity given is structural: CycleGAN handles one domain pair at a time, so four domains need twelve generators.

## Comparisons and traps

| Model | What it learns | The loss | The failure mode |
|---|---|---|---|
| Autoencoder | a deterministic encoder h and decoder | mean squared reconstruction error | no P(h\|X) is learned, so a random h decodes to noise |
| VAE | distributions Q(z\|X) and P(X\|z) | negative ELBO, a reconstruction term plus a KL term | without the KL term the encoder cheats and maps each x to its own narrow distribution |
| GAN | a generator mapping noise to samples, trained against a discriminator | the minimax objective | mode collapse |

- The AE hidden vector is not a distribution. The VAE fixes this by predicting a mean and a covariance.
- The VAE decoder assumes P(X|z) is Gaussian with unit variance, so it predicts only the mean.
- Sampling breaks differentiability, which is exactly what the reparameterization trick removes.
- The discriminator is updated k times per generator update, with the other network frozen.
- Pix2pix needs paired images, CycleGAN works unpaired, StarGAN covers many domains with one generator.

## Ten likely closed-book questions

1. How does a generative model differ from a discriminative one?
Answer: a discriminative model learns decision boundaries, a generative model learns P(x) and can create new samples.
Reason: the opening contrast of the module.

2. Why can a plain autoencoder not generate good new samples?
Answer: it learns h but never learns P(h|X), so most points in h space decode to meaningless output.
Reason: the stated limitation.

3. What makes an autoencoder under complete?
Answer: the hidden dimension is smaller than the input dimension and it behaves like a non linear PCA.
Reason: the under complete slide.

4. Why does the VAE loss carry a KL term?
Answer: to push the posterior toward the N(0,I) prior and stop the encoder mapping each x to its own narrow point.
Reason: the slides call it a regularizer.

5. State the VAE objective and name every symbol.
Answer: maximise over theta and phi the expectation of log P(X|z) minus the KL of the posterior against the prior.
Reason: the stated training objective.

6. What is the ELBO and why maximise it instead of log P(X)?
Answer: the two terms left after dropping a non negative KL term, and it bounds the likelihood from below.
Reason: the bound follows from the KL expansion.

7. Why is the reparameterization trick needed?
Answer: sampling makes the output non differentiable in X, and moving noise into epsilon restores the gradient path.
Reason: the slides answer no to end to end differentiability.

8. Write the GAN minimax objective and say who does what.
Answer: minimise over G and maximise over D the expectation of log D(x) plus the expectation of log of 1 minus D of G(z).
Reason: the slide titled loss function of GAN.

9. What is mode collapse and what causes it?
Answer: the generator emits a few repetitive outputs because it overfits the patterns that currently fool the discriminator.
Reason: the limitations slide gives symptom and cause.

10. What does StarGAN add over CycleGAN?
Answer: one generator for many domains, where CycleGAN needs a model per pair and ignores the other domains.
Reason: the CycleGAN scalability limitation.

## If you only remember five things

1. A generative model learns P(x) and samples from it, while a discriminative model only draws a boundary.
2. An autoencoder minimises squared reconstruction error but learns no distribution, so it cannot sample.
3. A VAE adds a KL regularizer to the reconstruction term, and together they form the ELBO it maximises.
4. The reparameterization trick turns sampling into z equals mu plus Sigma epsilon so gradients still flow.
5. A GAN plays a minimax game between generator and discriminator, and its known failure is mode collapse.
