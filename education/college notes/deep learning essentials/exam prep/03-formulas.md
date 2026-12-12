# Formula sheet: closed book, Casio FX-82MS

Everything a numerical in DA302 can need. Symbols are named in words under each formula. If a symbol is not named, it is the obvious one.

## Calculator habits for the FX-82MS

The sigmoid is where most marks leak, because it is four keystrokes too many when you are nervous.

For the sigmoid of z, type `( 1 + SHIFT ln ( - z ) ) x⁻¹`. `SHIFT ln` is e to the power, and `x⁻¹` is one over. Close the bracket before inverting or you invert only the last term.

Then do not retype the output. The answer sits in `Ans`. The sigmoid slope is `Ans ( 1 - Ans )`, which is three keystrokes and cannot disagree with the value you just got.

Store what you will reuse. `SHIFT RCL` writes to A, B, C, D, E, F or M, and `RCL` reads it back. On a backprop chain, put each net value in a letter and never key a number twice.

`a b/c` converts a decimal to a fraction and back. Use it to check that 0.3037 is 0.30368 rounded and not a typo.

Watch the one classic error: `EXP` is ten to the power, `SHIFT ln` is e to the power. Sigmoids use e. `EXP` in a sigmoid gives an answer that looks plausible and is wrong.

## Sigmoid and its slope

$$\sigma(z)=\frac{1}{1+e^{-z}}, \qquad \sigma'(z)=\sigma(z)\left(1-\sigma(z)\right)$$

z is the net value at the unit, the weighted sum plus bias. The slope comes free once you have the output, which is why the backward pass reuses forward values.

At z equal to 0 the output is 0.5 and the slope is 0.25. That pair is worth memorising.

## Forward pass

$$net = \sum_i w_i x_i + b, \qquad out = \sigma(net)$$

w is a weight, x an input, b the bias, net the pre-activation, out the post-activation.

## Error for the worked network

$$E_{total}=\frac{1}{2}\sum_{k}\left(t_k-o_k\right)^2=E_{o1}+E_{o2}$$

t is the target, o the output, and the half cancels the 2 that falls out of the square.

## Backpropagation, the four lines that matter

Output delta:

$$\delta_{o}=-\left(t_o-o_o\right)\cdot o_o\left(1-o_o\right)$$

Weight gradient at the output layer:

$$\frac{\partial E}{\partial w}=\delta_o \cdot out_{below}$$

Hidden delta, summing every path:

$$\delta_{h}=\left(\sum_k \delta_k w_k\right)\cdot o_h\left(1-o_h\right)$$

Weight gradient at the hidden layer:

$$\frac{\partial E}{\partial w}=\delta_h \cdot input_{below}$$

Update, applied only after every gradient is computed:

$$w_{new}=w-\eta\frac{\partial E}{\partial w}$$

## Softmax and cross entropy

$$\hat{y}_j=\frac{e^{a_j}}{\sum_i e^{a_i}}, \qquad L=-\sum_c y_c\log\hat{y}_c=-\log\hat{y}_l$$

a is the pre-activation at the output, y hat the predicted probability, y the one hot target, l the true class. With a one hot target the whole sum collapses to the log of the probability given to the correct class.

Gradient of softmax with cross entropy, which is the pair examiners like because it simplifies:

$$\frac{\partial L}{\partial a}=\hat{y}-y$$

## Loss and metrics

$$MSE=\frac{1}{n}\sum\left(P_i-A_i\right)^2, \quad MAE=\frac{1}{n}\sum\left|P_i-A_i\right|, \quad RMSE=\sqrt{MSE}$$

$$Accuracy=\frac{TP+TN}{TP+TN+FP+FN}, \quad Precision=\frac{TP}{TP+FP}, \quad Recall=\frac{TP}{TP+FN}$$

$$Specificity=\frac{TN}{TN+FP}, \qquad F_1=\frac{2PR}{P+R}$$

## Convolution

Output size in one dimension:

$$out=\frac{In-K+2P}{S}+1$$

In is the input size, K the kernel or filter size, P the padding, S the stride. Integer result. If it does not come out integer, the question has a typo or you misread the stride.

Same padding for stride 1:

$$P=\frac{K-1}{2}$$

Parameter count of one convolution layer:

$$params=\left(K\cdot K\cdot D_{in}+1\right)\cdot F$$

D is the input depth or channels, F the number of filters. The plus one is the bias per filter.

Receptive field through a stack:

$$R_l=R_{l-1}+\left(K_l-1\right)j_{l-1}, \qquad j_l=j_{l-1}S_l$$

R is the receptive field, j the jump or effective stride, starting from R=1 and j=1.

Compute cost:

$$FLOPs=H_{out}W_{out}C_{out}\left[2K_hK_wC_{in}\right]$$

For a dense layer:

$$FLOPs=2N_{in}N_{out}$$

## Batch normalisation

$$\hat{x}=\frac{x-\mu_B}{\sqrt{\sigma_B^2+\epsilon}}, \qquad y=\gamma\hat{x}+\beta$$

mu and sigma are the batch mean and variance, gamma and beta are learned scale and shift. At inference you use the running averages, not the batch.

## Optimisers

Plain gradient descent:

$$w_{t+1}=w_t-\eta\nabla L(w_t)$$

Momentum:

$$u_t=\gamma u_{t-1}+\eta\nabla L(w_t), \qquad w_{t+1}=w_t-u_t$$

where u is the accumulated update and gamma the momentum coefficient.

Adagrad:

$$\eta_t=\frac{\eta}{\sqrt{\alpha_t+\epsilon}}, \qquad \alpha_t=\sum_{i=1}^{t}g_i^2, \qquad w_{t+1}=w_t-\eta_t g_t$$

alpha accumulates squared gradients from the start and never decays, so the step shrinks monotonically.

RMSProp:

$$v_t=\beta v_{t-1}+\left(1-\beta\right)g_t^2, \qquad w_{t+1}=w_t-\frac{\eta}{\sqrt{v_t+\epsilon}}g_t$$

v is a decaying average of squared gradients, so old history fades.

Adam:

$$m_t=\beta_1m_{t-1}+\left(1-\beta_1\right)g_t, \qquad v_t=\beta_2v_{t-1}+\left(1-\beta_2\right)g_t^2$$

$$\hat{m}_t=\frac{m_t}{1-\beta_1^{t}}, \qquad \hat{v}_t=\frac{v_t}{1-\beta_2^{t}}, \qquad w_{t+1}=w_t-\alpha\frac{\hat{m}_t}{\sqrt{\hat{v}_t}+\epsilon}$$

m is the first moment, a momentum of gradients. v is the second moment, a momentum of squared gradients. The hats are bias correction, and the exponent is the step number t, not a multiplier.

The slide prints 1 minus beta 2 in the denominator of m hat. That is a slip on the slide. The correction for m uses beta 1. Answer with beta 1 unless the question explicitly says to follow the slide.

## Regularisation and capacity

$$L_{reg}(w)=L(w)+\lambda\lVert w\rVert^2$$

lambda controls the penalty. L2 shrinks every weight smoothly and proportionally. The deck covers L2 only, and the bank never asks about L1, so treat L1 as one line of contrast and nothing more: it adds lambda times the sum of absolute weights and can produce exact zeros, which L2 never does.

$$Bias=E[\hat{f}(x)]-f(x), \qquad Var=E\left[\left(\hat{f}(x)-E[\hat{f}(x)]\right)^2\right]$$

Bias is the average gap from the truth over resampled training sets. Variance is the spread around that average. High bias underfits, high variance overfits.

Dropout: at training time each unit is kept with probability p and the survivors are scaled by one over p, so the expected activation is unchanged. At inference nothing is dropped and nothing is scaled.

## Recurrent networks

$$s_i=\sigma\left(Ux_i+Ws_{i-1}+b\right), \qquad y_i=O\left(Vs_i+c\right)$$

U maps input to state, W maps the previous state forward, V maps state to output. The same U, W, V are reused at every step.

$$L=\sum_{t=1}^{T}L_t, \qquad L_t=-\log y_{tc}$$

BPTT accumulates the gradient over every step and every path:

$$\frac{\partial L}{\partial W}=\sum_{t=1}^{T}\frac{\partial L_t}{\partial W}, \qquad \frac{\partial s_t}{\partial s_k}=\prod_{j=k}^{t-1}\mathrm{diag}\left(\sigma'(a_j)\right)W$$

A product of many Jacobians, which is the whole vanishing gradient story:

$$\left\lVert\frac{\partial s_t}{\partial s_k}\right\rVert\le\left(\gamma\lambda\right)^{t-k}$$

gamma is at most 0.25 for the logistic sigmoid and at most 1 for tanh, because the derivative is bounded. lambda bounds the weight matrix norm. If gamma times lambda is below one, the product decays and the gradient vanishes. Above one, it can blow up.

## LSTM

$$f_t=\sigma\left(W_fh_{t-1}+U_fx_t+b_f\right), \qquad i_t=\sigma\left(W_ih_{t-1}+U_ix_t+b_i\right)$$

$$o_t=\sigma\left(W_oh_{t-1}+U_ox_t+b_o\right), \qquad \tilde{s}_t=\sigma\left(Wh_{t-1}+Ux_t+b\right)$$

$$s_t=f_t\odot s_{t-1}+i_t\odot\tilde{s}_t, \qquad h_t=o_t\odot\tanh\left(s_t\right)$$

f is the forget gate, i the input gate, o the output gate, s tilde the candidate, s the cell state, h the hidden state, and the circled dot is elementwise product. The cell state is added to rather than multiplied through, which is why the gradient survives long gaps.

The slide prints f sub t where the diagram needs o sub t in the last line. Use o.

## GRU

$$o_t=\sigma\left(W_os_{t-1}+U_ox_t+b_o\right), \qquad i_t=\sigma\left(W_is_{t-1}+U_ix_t+b_i\right)$$

$$\tilde{s}_t=\sigma\left(W\left(o_t\odot s_{t-1}\right)+Ux_t+b\right), \qquad s_t=\left(1-i_t\right)\odot s_{t-1}+i_t\odot\tilde{s}_t$$

Two gates, not three. The reset gate o scales the previous state before the candidate. The update gate i trades candidate against retained state, and one minus i replaces the forget gate because the two are tied.

## Attention

$$e_{jt}=f_{ATTN}\left(s_{t-1},c_j\right), \qquad \alpha_{jt}=\frac{e^{e_{jt}}}{\sum_{j'=1}^{M}e^{e_{j't}}}$$

$$c_t=\sum_{i=1}^{n}\alpha_{ti}h_i$$

e is the score, alpha the weight after softmax, c the context vector, h the encoder states, s the decoder state. The weights sum to one because they are a softmax over the input positions.

Additive scoring:

$$e_{jt}=V_{att}^{T}\tanh\left(U_{attn}s_{t-1}+W_{attn}c_j\right)$$

## Generative models

Autoencoder loss:

$$\min_{W,W^*,b,c}\frac{1}{m}\sum_{i=1}^{m}\left\lVert\hat{x}_i-x_i\right\rVert^2$$

x hat is the reconstruction, x the input, h the bottleneck code.

VAE objective, the evidence lower bound, maximised over encoder theta and decoder phi:

$$\max_{\theta,\phi}\ \mathbb{E}_{z\sim Q_\theta\left(z\mid X\right)}\left[\log P_\phi\left(X\mid z\right)\right]-\mathrm{KL}\left[Q_\theta\left(z\mid X\right)\parallel P_\phi\left(z\right)\right]$$

The first term rewards reconstruction, the second pulls the latent distribution towards the prior. For a diagonal Gaussian prior the KL has a closed form:

$$\mathrm{KL}=\frac{1}{2}\left[\mathrm{tr}\,\Sigma+\mu^{T}\mu-k-\log\det\Sigma\right]$$

k is the latent dimension. The reparameterisation trick, which is what makes it trainable:

$$z=\mu+\Sigma*\varepsilon, \qquad \varepsilon\sim\mathcal{N}\left(0,I\right)$$

GAN objective:

$$\min_G\max_D\ \mathbb{E}_{x\sim p_{data}}\log D(x)+\mathbb{E}_{z\sim p(z)}\log\left[1-D\left(G\left(z\right)\right)\right]$$

D outputs the probability of real. G tries to make that probability zero. Mode collapse is when G maps many z to one output. CycleGAN adds a cycle consistency loss so the two generators invert each other.

## Perceptron

$$y=1 \text{ if } \sum_i w_ix_i\ge 0, \quad 0 \text{ otherwise}$$

$$w_i \leftarrow w_i+\eta\left(t-y\right)x_i$$

The rule changes a weight only when the prediction is wrong. A single perceptron cannot do XOR because one straight line cannot separate the two classes.

## Image quality metrics

$$PSNR=10\log_{10}\frac{MAX_I^2}{MSE}$$

MAX is the largest pixel value, 255 for 8 bit images. Higher is better. It is a ratio of the peak to the error, so it says nothing about structure.

$$SSIM=\frac{\left(2\mu_x\mu_y+C_1\right)\left(2\sigma_{xy}+C_2\right)}{\left(\mu_x^2+\mu_y^2+C_1\right)\left(\sigma_x^2+\sigma_y^2+C_2\right)}$$

Range is 1 for identical images down to 0. mu is the local mean, sigma the local variance and covariance, and C is a small constant that stops division by zero.
