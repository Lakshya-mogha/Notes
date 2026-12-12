# Videos, module by module

Every link here was checked against YouTube's own metadata, so the title and channel are real. None is a guessed URL. They are also now sitting at the top of each module sheet, so you never need this file open while studying.

## The rule

You have roughly fifteen hours and two closed-book papers. Video is the most expensive way to study per mark, because it is passive and you cannot skim it. So: one video per hard idea, at 1.5 speed, with the sheet open beside you and a pen moving.

Watch only where a mechanism will not form in your head from the text. That is true for backpropagation, convolution and attention. It is not true for optimiser lists, architecture tables, or anything in cloud.

If a video starts explaining something you already know, close it. The skill you are building is recall, and recall is built by producing answers, not by watching someone else produce them.

## The list

| Module | Video | Why this one |
|---|---|---|
| 1 | 3Blue1Brown, But what is a neural network? https://www.youtube.com/watch?v=aircAruvnKk | The layer picture and what a weight means geometrically. Watch first if the course has felt abstract. |
| 1 | Feature extraction, ML versus DL https://www.youtube.com/watch?v=yd6XNKqtCZA | Small channel, but it is exactly the module's framing question. |
| 2 | StatQuest, Essential main ideas of neural networks https://www.youtube.com/watch?v=CqOfi41LfDw | Perceptron as a line, step function, weights as direction. |
| 2 | McCulloch-Pitts neuron model https://www.youtube.com/watch?v=vsV95EDHyu8 | Dry lecture, but the clearest walkthrough of the MP threshold logic. |
| 3 | 3Blue1Brown, Gradient descent, how networks learn https://www.youtube.com/watch?v=IHZwWFHWa-w | Why the update is minus the gradient, on an animated loss surface. |
| 3 | StatQuest, Gradient descent step by step https://www.youtube.com/watch?v=sDv4f4s2SB8 | The arithmetic version, closer to a numerical question. |
| 4 | 3Blue1Brown, Backpropagation calculus https://www.youtube.com/watch?v=tIeHLnjs5U8 | The one to watch tonight. Shows why a hidden delta sums over paths. |
| 4 | StatQuest, Backpropagation main ideas https://www.youtube.com/watch?v=IN2XmBhILt4 | Slower and more mechanical. Use instead of the first, not after it. |
| 4 | Karpathy, spelled-out intro to backpropagation https://www.youtube.com/watch?v=VMj-3S1tku0 | Two and a half hours of building autograd from scratch. Post-exam viewing, not tonight. |
| 5 | StatQuest, Stochastic gradient descent https://www.youtube.com/watch?v=vMh0zPT0tLI | Why one example per update behaves differently from the whole set. |
| 5 | ByteQuest, Adam explained visually https://www.youtube.com/watch?v=MWZakqZDgfQ | Two moments, bias correction, the update. Adam is the commonest correct option here. |
| 5 | StatQuest, Ridge regression https://www.youtube.com/watch?v=Q81RR3yKn30 | Only for the L2 penalty picture. |
| 6 | 3Blue1Brown, But what is a convolution? https://www.youtube.com/watch?v=KuXjwB4LzSA | The sliding window. Skip the last third, it is the Fourier trick and not in this course. |
| 6 | StatQuest, Image classification with CNNs https://www.youtube.com/watch?v=HGwBXDKFk9I | Does the arithmetic on small grids, which is what the numericals ask for. |
| 7 | CodeEmporium, Backpropagation by hand https://www.youtube.com/watch?v=12-HUfbyGso | The same hand computation as the module, step by step. |
| 7 | Deep Learning with Yacine, derivation step by step https://www.youtube.com/watch?v=p_domXuoW60 | Only if you want the derivation written out. Do not watch both. |
| 8 | rupert ai, ResNet explained in under 10 minutes https://www.youtube.com/watch?v=o_3mboe1jYI | The skip connection, which is most of the examinable content here. |
| 8 | Vizuara, ResNet and vanishing gradients https://www.youtube.com/watch?v=OE3XNTBy0hA | Same idea, more on the gradient argument. |
| 9 | StatQuest, Recurrent neural networks https://www.youtube.com/watch?v=AsNTP8Kwu80 | The hidden state carried through time, and why one weight matrix is shared. |
| 10 | StatQuest, LSTM clearly explained https://www.youtube.com/watch?v=YCzL96nL7j0 | The three gates drawn rather than derived. Best video for this module. |
| 10 | 3Blue1Brown, Attention in transformers step by step https://www.youtube.com/watch?v=eMlx5fFNoYc | What an attention weight means and why it is a softmax over positions. |
| 11 | CodeEmporium, Variational autoencoders explained https://www.youtube.com/watch?v=fcvYpzHmhvA | Encoder as a distribution rather than a point, and where the KL term comes from. |
| 11 | Luis Serrano, A friendly introduction to GANs https://www.youtube.com/watch?v=8L11aMN5KY8 | Generator and discriminator as a game, no maths to survive. |
| 12 | rupert ai, The U-Net explained in 10 minutes https://www.youtube.com/watch?v=NhdzGfB1q74 | Only for the segmentation case. |

## Where there is no video, and why

The GRU has none here. It is the LSTM with two gates and a tied forget gate, and the comparison table on the module 10 sheet is faster than any video.

Dropout and the bias variance decomposition are not covered well by any of the links above. The module 5 sheet is the better source.

LeNet, VGG, GoogLeNet, MobileNet, DenseNet and SegNet have no video worth adding. They are rows in a table.

Module 12 is a list of case studies and the bank asks nothing from it. One U-Net video is the whole allowance.

## The thing that beats video

`backprop-walkthrough.html`. Ten steps through the module 4 network with the slide's own numbers, showing which wire carries which quantity, why the hidden delta is a sum, and why the weights do not move until the pass finishes. You control the pace, and every number matches what the exam will ask.

Open it, click next ten times, then close it and do the numeric pass on paper.
