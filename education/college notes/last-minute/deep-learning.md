# Deep learning, last minute

Every formula from modules 1 to 12 with symbols named. LaTeX, so it renders in Obsidian.

## If you only have twenty minutes

Module 4, then module 6 arithmetic, then module 5 optimisers, then module 10 gates. Those four are the numerical section plus most of the multiple-correct surface.

## Module 1: introduction

Deep learning learns its own features. Classical machine learning needs hand made features first. That sentence is most of the module.

Extractors named in the deck: LBP, LTP, HOG, SIFT, GLCM. Local binary pattern, with centre pixel $g_c$ and $f$ equal to 1 when a neighbour is at least the centre:

$$LBP=\sum_{p=1}^{P}2^{p-1}f\left(g_p-g_c\right)$$

LTP does the same with a tolerance band $t$, giving an upper and a lower pattern.

Classification measures from $TP$, $TN$, $FP$, $FN$:

$$Accuracy=\frac{TP+TN}{TP+TN+FP+FN}\qquad Precision=\frac{TP}{TP+FP}$$

$$Recall=\frac{TP}{TP+FN}\qquad Specificity=\frac{TN}{TN+FP}\qquad F_1=\frac{2PR}{P+R}$$

Regression errors, with predictions $P_i$ and actuals $A_i$:

$$MSE=\frac{1}{n}\sum\left(P_i-A_i\right)^2\quad MAE=\frac{1}{n}\sum\left|P_i-A_i\right|\quad RMSE=\sqrt{MSE}$$

MSE punishes outliers harder. RMSE carries target units. MAE does not weight large errors specially.

## Module 2: MP neuron and perceptron

MP neuron, binary inputs, fixed threshold, no learnable weights:

$$g(x)=\sum_{i=1}^{n}x_i\ge\theta$$

For AND over $n$ inputs set $\theta=n$. For OR set $\theta=1$. There is also an inhibitory condition, that no inhibitory input is 1.

Perceptron, with the bias folded in as $w_0=-\theta$ on a constant input $x_0=1$:

$$y=1\text{ if }\sum_{i=0}^{n}w_ix_i\ge 0$$

Learning rule, which changes a weight only when the prediction is wrong:

$$w_i\leftarrow w_i+\eta\left(t-y\right)x_i$$

A single perceptron cannot do XOR, because one hyperplane cannot separate the classes. A network can.

Sigmoid neuron, and its loss:

$$y=\frac{1}{1+e^{-w^{T}x}}\qquad L(w,b)=\frac{1}{N}\sum_{i=1}^{N}\left(y_i-f\left(x_i\right)\right)^2$$

Guesswork fails because the parameter count runs to millions.

## Module 3: gradient descent and feed forward networks

The update, with the minus because the gradient points uphill:

$$w_{t+1}=w_t-\eta\nabla_w\qquad b_{t+1}=b_t-\eta\nabla_b$$

Sigmoid derivative, obtained by the quotient rule and written in terms of the output:

$$\frac{\partial}{\partial w}\frac{1}{1+e^{-(wx+b)}}=f(x)\left(1-f(x)\right)x$$

Gradient for one example, then averaged over $N$:

$$\nabla_w=2\left(f(x)-y\right)f(x)\left(1-f(x)\right)x$$

$$\nabla_w=\frac{2}{N}\sum_{i=1}^{N}\left(f(x_i)-y_i\right)f(x_i)\left(1-f(x_i)\right)x_i$$

A feed forward network layer by layer, with weight matrix $W_i$, bias $b_i$, activation $g$:

$$a_i=W_ih_{i-1}+b_i\qquad h_i=g\left(a_i\right)\qquad f(x)=h_L=O\left(a_L\right)$$

Softmax and cross entropy, where $l$ is the true class:

$$\hat{y}_j=\frac{e^{a_{L,j}}}{\sum_{i=1}^{k}e^{a_{L,i}}}\qquad L(\theta)=-\sum_{c=1}^{k}y_c\log\hat{y}_c=-\log\hat{y}_l$$

With a one hot target the sum collapses to minus the log of the probability given to the true class.

## Module 4: backpropagation

Sigmoid slope, maximum 0.25 at $a=0.5$:

$$\frac{\partial a}{\partial z}=a\left(1-a\right)$$

Forward pass at one unit:

$$net_{h1}=w_1i_1+w_3i_2+b_1\qquad out_{h1}=\sigma\left(net_{h1}\right)$$

Total error, with target $t$ and output $o$:

$$E_{total}=\frac{1}{2}\sum_{k}\left(t_k-o_k\right)^2$$

Output delta, minus residual times slope:

$$\delta_o=\frac{\partial E}{\partial net_o}=-\left(t_o-o_o\right)o_o\left(1-o_o\right)$$

Output weight gradient, the last factor being the activation feeding that weight:

$$\frac{\partial E}{\partial w}=\delta_o\cdot out_{below}$$

Hidden delta, summing every path to the loss:

$$\frac{\partial E}{\partial out_h}=\sum_k\delta_kw_k\qquad \delta_h=\left(\sum_k\delta_kw_k\right)o_h\left(1-o_h\right)$$

Hidden weight gradient, and the update, which waits until every gradient exists:

$$\frac{\partial E}{\partial w}=\delta_h\cdot input_{below}\qquad w_{new}=w-\eta\frac{\partial E}{\partial w}$$

Softmax with cross entropy collapses to prediction minus target:

$$\frac{\partial L}{\partial a_L}=\hat{y}-y$$

Layer form, with $\odot$ elementwise:

$$\nabla_{W_k}L=\nabla_{a_k}L\cdot h_{k-1}^{T}\qquad \nabla_{b_k}L=\nabla_{a_k}L\qquad \nabla_{a_i}L=\nabla_{h_i}L\odot\left[g'\left(a_{ik}\right)\right]$$

Worked numbers, learning rate 0.5. $net_{h1}=0.3775$, $out_{h1}=0.5933$. $net_{h2}=0.3975$, $out_{h2}=0.5981$. $net_{o1}=1.1364$, $out_{o1}=0.7570$. $net_{o2}=1.1959$, $out_{o2}=0.7678$. $E_{total}=0.3037$. $\delta_{o1}=0.1374$. $w_5$ gradient $0.0815$, so $0.40\to0.3593$. Hidden delta $0.00895$, $w_1$ gradient $0.00045$, so $0.15\to0.1498$.

## Module 5: optimisation and regularisation

Descent, then momentum where $u$ is the accumulated update:

$$w_{t+1}=w_t-\eta\nabla L\left(w_t\right)\qquad u_t=\gamma u_{t-1}+\eta\nabla L\left(w_t\right)\qquad w_{t+1}=w_t-u_t$$

Nesterov evaluates the gradient at the lookahead point, $w_t-\gamma u_{t-1}$.

Adagrad, which sums every squared gradient so the rate decays monotonically:

$$\eta_t'=\frac{\eta}{\sqrt{\alpha_t+\epsilon}}\qquad \alpha_t=\sum_{i=1}^{t}g_i^2$$

RMSProp, moving average instead of a sum, which fixes that decay:

$$v_t=\beta v_{t-1}+\left(1-\beta\right)g_t^2\qquad w_{t+1}=w_t-\frac{\eta}{\sqrt{v_t+\epsilon}}g_t$$

Adam, with bias correction. The deck prints $\beta_2$ in the first denominator, which is a slide slip, since the first moment uses $\beta_1$:

$$m_t=\beta_1m_{t-1}+\left(1-\beta_1\right)g_t\qquad v_t=\beta_2v_{t-1}+\left(1-\beta_2\right)g_t^2$$

$$\hat{m}_t=\frac{m_t}{1-\beta_1^{t}}\qquad \hat{v}_t=\frac{v_t}{1-\beta_2^{t}}\qquad w_{t+1}=w_t-\alpha\frac{\hat{m}_t}{\sqrt{\hat{v}_t}+\epsilon}$$

Batch descent does one update per epoch. SGD one per example, so the gradient is an approximation and the path is noisy. Mini batch sits between.

$$Bias=E\left[\hat{f}(x)\right]-f(x)\qquad Var=E\left[\left(\hat{f}(x)-E\left[\hat{f}(x)\right]\right)^2\right]$$

High bias underfits. High variance overfits.

L2 with no half in front in this deck, so the gradient term carries a factor of two:

$$\hat{L}(w)=L(w)+\lambda\lVert w\rVert^2$$

Activations, with $z$ the pre-activation and $a$ the output:

| Activation | Form | Range | Derivative |
|---|---|---|---|
| Sigmoid | $\frac{1}{1+e^{-z}}$ | 0 to 1 | $a(1-a)$, max 0.25 |
| Tanh | $\frac{e^{z}-e^{-z}}{e^{z}+e^{-z}}$ | -1 to 1 | $1-a^2$ |
| ReLU | $\max(0,z)$ | 0 upward | 1 above, 0 below, undefined at 0 |
| Leaky ReLU | $\max(\alpha z,z)$ | all | 1 above, $\alpha$ below |

Dropout is active in training only, keeps a unit with probability $p$, and scales survivors by $1/p$ so the expected activation is unchanged. At inference nothing is dropped and nothing is scaled.

## Module 6: convolution

Why. A dense layer on $256\times256\times3$ into 1000 units is $196608\times1000=196{,}608{,}000$ weights, and it loses spatial structure.

Output size, where $N$ input, $K$ filter, $P$ padding, $S$ stride. Floor before adding one:

$$out=\left\lfloor\frac{N-K+2P}{S}\right\rfloor+1$$

Same padding at stride 1:

$$P=\frac{K-1}{2}$$

Parameters, where $D_1$ is input channels and $F$ filters. The bracket is one filter plus its one bias:

$$params=\left(K^2D_1+1\right)F$$

FLOPs, two taps per multiply and accumulate:

$$\mathrm{FLOPs}=H_{out}W_{out}C_{out}\left[2k_hk_wC_{in}\right]$$

Receptive field and jump, with $k_{eff}=d\left(K-1\right)+1$ for dilation $d$:

$$R_l=R_{l-1}+\left(K_l-1\right)j_{l-1}\qquad j_l=j_{l-1}S_l$$

Worked. $32\times32$ in, $5\times5$ filter, stride 1, no padding gives 28. Three $3\times3$ layers at stride 1 give fields 3, 5, 7. At stride 2 they give 3, 7, 15, 31.

Pooling has no learnable parameters and never changes the channel count.

Batch normalisation with learned $\gamma$ and $\beta$:

$$\hat{x}=\frac{x-\mu_B}{\sqrt{\sigma_B^2+\epsilon}}\qquad y=\gamma\hat{x}+\beta$$

Training uses batch statistics, inference uses running averages. Layer norm works across channels and space within one example. Instance norm per example per channel. Group norm across a fixed group of channels, which is why it survives small batches.

Depthwise separable splits spatial and channel work, and on the deck's own numbers costs 70 parameters against 280.

## Module 7: CNN backpropagation and cost

The filter gradient is the input convolved with the loss gradient, not the filter with itself:

$$\frac{\partial L}{\partial F}=X*\frac{\partial L}{\partial O}\qquad \frac{\partial L}{\partial F_{ij}}=\sum_{k}\frac{\partial L}{\partial O_k}X_{i+d_k,\,j+d_w}$$

Parameters and compute diverge. Parameters sit in the dense layers, about 2.1 million of 2.12 million on the deck's network. Compute sits in the convolution layers.

$$\mathrm{params}_{conv}=\left(k_hk_wC_{in}+1\right)C_{out}\quad \mathrm{FLOPs}_{conv}=H_{out}W_{out}C_{out}\left[2k_hk_wC_{in}\right]$$

$$\mathrm{FLOPs}_{fc}=2N_{in}N_{out}\qquad MACs=\frac{\mathrm{FLOPs}}{2}$$

## Module 8: architectures

| Architecture | Year | Key idea | Numbers |
|---|---|---|---|
| LeNet-5 | 1990s | Convolution plus average pooling for characters | $32\times32$ in, 6 then 16 filters, 120, 84, 10 |
| AlexNet | 2012 | ReLU, dropout, two GPUs | 5 conv plus 3 fully connected, about 60M parameters |
| VGGNet | 2014 | Many stacked $3\times3$ filters | 16 to 19 layers, about 138M parameters |
| GoogLeNet | 2014 | Inception with parallel $1\times1$, $3\times3$, $5\times5$ | about 22 layers, about 5M parameters |
| ResNet | 2015 | Identity shortcut | 152 layers, 3.57 percent ensemble error |
| MobileNet | 2017 | Depthwise separable convolution | built for mobile and embedded |
| DenseNet | not given | Concatenation and feature reuse | transition layers between blocks |
| SegNet | not given | Encoder decoder with stored pooling indices | 134M to 14.7M, no fully connected layers |

The $1\times1$ convolutions in GoogLeNet cut channel count, which is why 22 layers carry fewer parameters than VGG's 16.

## Module 9: recurrent networks

State and output, with $U$ input to state, $W$ state forward, $V$ state to output:

$$s_i=\sigma\left(Ux_i+Ws_{i-1}+b\right)\qquad y_i=O\left(Vs_i+c\right)$$

Loss over time, with $y_{tc}$ the probability of the true symbol:

$$L(\theta)=\sum_{t=1}^{T}L_t(\theta)\qquad L_t(\theta)=-\log\left(y_{tc}\right)$$

BPTT accumulates over every path, and the chain becomes a product of Jacobians:

$$\frac{\partial L}{\partial W}=\sum_{t=1}^{T}\frac{\partial L_t}{\partial W}\qquad \frac{\partial s_t}{\partial s_k}=\prod_{j=k}^{t-1}\mathrm{diag}\left(\sigma'\left(a_j\right)\right)W$$

The bound that decides vanishing against exploding, where $\gamma$ is at most 0.25 for sigmoid and at most 1 for tanh:

$$\left\lVert\frac{\partial s_t}{\partial s_k}\right\rVert\le\left(\gamma\lambda\right)^{t-k}$$

Below one, vanish. Above one, explode, and clipping is the fix. Truncation limits how far back you look.

Limits of a plain RNN: long range information dilutes, training is sequential, and the fixed size state is a bottleneck.

## Module 10: LSTM, GRU, attention

The problem. An RNN overwrites one state each step, so early content becomes unreadable.

LSTM, with $f$ forget, $i$ input, $o$ output, $\tilde{s}$ candidate, $s$ cell state, $h$ hidden state:

$$f_t=\sigma\left(W_fh_{t-1}+U_fx_t+b_f\right)\qquad i_t=\sigma\left(W_ih_{t-1}+U_ix_t+b_i\right)$$

$$o_t=\sigma\left(W_oh_{t-1}+U_ox_t+b_o\right)\qquad \tilde{s}_t=\sigma\left(Wh_{t-1}+Ux_t+b\right)$$

$$s_t=f_t\odot s_{t-1}+i_t\odot\tilde{s}_t\qquad h_t=o_t\odot\tanh\left(s_t\right)$$

The cell state is added, not multiplied. That sum is why the gradient survives long gaps, and it is the sentence to write if asked why LSTM beats RNN. The deck prints $f_t$ where the diagram needs $o_t$.

GRU, two gates, no separate cell state, forget tied to one minus update:

$$o_t=\sigma\left(W_os_{t-1}+U_ox_t+b_o\right)\qquad i_t=\sigma\left(W_is_{t-1}+U_ix_t+b_i\right)$$

$$\tilde{s}_t=\sigma\left(W\left(o_t\odot s_{t-1}\right)+Ux_t+b\right)\qquad s_t=\left(1-i_t\right)\odot s_{t-1}+i_t\odot\tilde{s}_t$$

Attention, with encoder states $h$ and decoder state $s_{t-1}$:

$$e_{jt}=f_{ATTN}\left(s_{t-1},h_j\right)\qquad \alpha_{jt}=\frac{\exp\left(e_{jt}\right)}{\sum_{j'}\exp\left(e_{j't}\right)}\qquad c_t=\sum_{i}\alpha_{ti}h_i$$

$$e_{jt}=V_{att}^{T}\tanh\left(U_{attn}s_{t-1}+W_{attn}h_j\right)$$

The weights sum to one because they are a softmax. Scores compute in parallel across positions, encoder states cannot.

## Module 11: generative models

Autoencoder, compress to a code then reconstruct:

$$h=g\left(Wx_i+b\right)\qquad \hat{x}_i=f\left(W^{*}h+c\right)\qquad \min\frac{1}{m}\sum_{i=1}^{m}\left\lVert\hat{x}_i-x_i\right\rVert^2$$

The code is a point, not a distribution, so a random code decodes to noise.

VAE objective, maximised over encoder $\theta$ and decoder $\phi$:

$$\max_{\theta,\phi}\ \mathbb{E}_{z\sim Q_\theta\left(z\mid X\right)}\left[\log P_\phi\left(X\mid z\right)\right]-\mathrm{KL}\left[Q_\theta\left(z\mid X\right)\parallel P_\phi\left(z\right)\right]$$

KL closed form with latent dimension $k$:

$$\mathrm{KL}=\frac{1}{2}\left[\mathrm{tr}\,\Sigma+\mu^{T}\mu-k-\log\det\Sigma\right]$$

Reparameterisation, which makes sampling differentiable. The deck writes $\Sigma$ where the standard deviation belongs:

$$z=\mu+\sigma\odot\varepsilon\qquad \varepsilon\sim\mathcal{N}\left(0,I\right)$$

GAN minimax. $D$ outputs the probability of real:

$$\min_G\max_D\ \mathbb{E}_{x\sim p_{data}}\log D(x)+\mathbb{E}_{z\sim p\left(z\right)}\log\left[1-D\left(G\left(z\right)\right)\right]$$

The generator wants $D$ high for fakes. Mode collapse is when $G$ maps many $z$ to one output. CycleGAN adds a cycle term:

$$\arg\min_{G,F}\max_{D_X,D_Y}\ L_{GAN}\left(G,D_Y,X,Y\right)+L_{GAN}\left(F,D_X,Y,X\right)+\lambda L_{cyc}\left(G,F\right)$$

## Module 12: applications

Emotion classification, deepfake detection, medical image analysis, moving object segmentation, multi weather restoration, underwater enhancement.

$$PSNR=10\log_{10}\frac{MAX_I^2}{MSE}$$

$$SSIM=\frac{\left(2\mu_x\mu_y+C_1\right)\left(2\sigma_{xy}+C_2\right)}{\left(\mu_x^2+\mu_y^2+C_1\right)\left(\sigma_x^2+\sigma_y^2+C_2\right)}$$

PSNR is pixel level, higher better. SSIM is structural and tracks human judgement better. NIQE and BRISQUE are better when lower. PSNR can be high while the image looks wrong, because blur spreads error thinly.

## The eight things to check before you walk in

Output size with the floor. Parameters with the plus one bias. FLOPs with the factor two. Receptive field with the jump. Sigmoid slope $a(1-a)$ peaking at 0.25. The module 4 chain from net to delta to gradient to update. The vanishing bound $\left(\gamma\lambda\right)^{t-k}$. The LSTM cell state being additive.
