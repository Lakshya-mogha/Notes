# Mock paper

Ninety minutes. 80 marks. Closed book. Scientific calculator allowed.

Do this on paper, in one sitting, without pausing and without opening a sheet. Marking yourself is worth nothing if you peeked. Write the question number and the answer only, no working, except in section C where the examiner wants the number.

Section A: 20 questions, 1 mark each.

Section B: 8 questions, 2 marks each. More than one option may be correct, and a partial answer earns nothing.

Section C: 12 numericals, 3 marks each. Give the number to three significant figures unless the question says otherwise.

Section D: 8 fill in the blanks, 1 mark each.

---

## Section A, MCQ, 20 marks

1. The derivative of the sigmoid with respect to its pre-activation is largest when the output equals
   a) 0 b) 0.5 c) 1 d) the derivative is constant

2. A hidden unit receives inputs 0.05 and 0.10 through weights 0.15 and 0.20, with bias 0.35. Its net value is
   a) 0.3575 b) 0.3775 c) 0.3975 d) 0.4175

3. Which optimiser divides the step by the square root of the sum of all past squared gradients
   a) Momentum b) RMSProp c) Adagrad d) Adam

4. The central innovation in ResNet is
   a) dropout b) the identity shortcut c) depthwise separable convolution d) inception modules

5. A convolution layer has kernel 3 by 3, 3 input channels, 16 filters and a bias per filter. Its parameter count is
   a) 144 b) 432 c) 448 d) 464

6. A 32 by 32 input passes through a 5 by 5 filter with stride 1 and no padding. The output size is
   a) 26 b) 27 c) 28 d) 29

7. Which gate does the GRU not have
   a) update b) reset c) forget d) output

8. The bias corrected first moment in Adam is
   a) m over 1 minus beta 2 to the t b) m over 1 minus beta 1 to the t c) m times 1 minus beta 1 to the t d) m over the square root of v

9. In a typical CNN classifier, the parameters are dominated by
   a) the convolution layers b) the pooling layers c) the fully connected layers d) the activation layers

10. The correct output layer and loss for a five class classification problem are
    a) sigmoid with squared error b) softmax with cross entropy c) linear with cross entropy d) sigmoid with cross entropy

11. At inference time, dropout
    a) drops units with probability p b) drops units and scales by one over p c) is switched off entirely d) scales activations up by p

12. Which regulariser drives small weights to exactly zero
    a) L1 b) L2 c) dropout d) batch normalisation

13. The maximum value of the sigmoid derivative is
    a) 0.1 b) 0.25 c) 0.5 d) 1

14. GoogLeNet has approximately how many parameters
    a) 5 million b) 60 million c) 138 million d) 500 million

15. The vanishing gradient in BPTT comes from
    a) too small a learning rate b) a product of Jacobians across time steps c) too few hidden units d) the softmax output

16. Which image quality metric is better when lower
    a) PSNR b) SSIM c) NIQE d) entropy

17. For tanh, the bound gamma on the derivative is at most
    a) 0.25 b) 0.5 c) 1 d) 4

18. A trained autoencoder is given a random code vector it has never seen. Its decoder output is
    a) the nearest training image b) noise c) the mean image d) always zeros

19. AlexNet has approximately how many parameters
    a) 5 million b) 60 million c) 138 million d) 1 billion

20. A pooling layer has
    a) one weight per window b) no learnable parameters c) the same parameters as a convolution layer d) one bias per channel

---

## Section B, MSQ, 16 marks

21. Which statements about the hidden layer delta in a two output network are true
    a) It sums one term per path to the loss
    b) It is multiplied by the sigmoid slope at the hidden unit
    c) It depends only on the output unit nearest to it
    d) Changing the learning rate changes its value

22. Which statements about Adam are true
    a) It keeps a per parameter effective step size
    b) It uses a momentum of gradients and a momentum of squared gradients
    c) It uses two decay rates, beta 1 and beta 2
    d) Its effective step grows with the accumulated sum of squared gradients

23. Which statements about dropout are true
    a) It is active only during training
    b) Surviving units are scaled by one over the keep probability during training
    c) It reduces co-adaptation between units
    d) It is applied at inference to average over sub-networks

24. Which statements about convolution are true
    a) A convolution layer's parameter count is independent of the input image size
    b) Increasing the kernel size with stride and padding fixed reduces the output size
    c) Padding of K minus 1 over 2 preserves the size when the stride is 1
    d) A pooling layer has learnable weights

25. Which statements comparing LSTM and GRU are true
    a) LSTM has three gates and GRU has two
    b) The GRU keeps a separate cell state and hidden state
    c) GRU gate inputs are the state at the previous step, not the hidden state
    d) The GRU's update gate implicitly sets the forget gate to one minus itself

26. Which statements about gradients in sequence models are true
    a) Gamma is at most 0.25 for the logistic sigmoid
    b) A product of Jacobians with norm below one makes the gradient vanish
    c) Gradient clipping addresses exploding gradients
    d) Raising the learning rate fixes vanishing gradients

27. Which statements about GANs are true
    a) The discriminator estimates the probability that a sample is real
    b) The discriminator is often updated several times per generator update
    c) Mode collapse is when the generator produces limited variety
    d) The generator's loss rewards making the discriminator output low for fake samples

28. Which statements about batch normalisation are true
    a) Training uses the current batch statistics
    b) Inference uses running averages rather than the batch
    c) Gamma and beta are learned scale and shift parameters
    d) It uses the current batch statistics at inference

---

## Section C, numericals, 36 marks

29. An input of 227 by 227 passes through a filter of 11 by 11, stride 4, no padding. Give the output size.

30. A convolution layer has kernel 5 by 5, 16 input channels, 32 filters, and a bias per filter. Give the parameter count.

31. A fully connected layer maps 512 units to 10 units with a bias per output. Give the parameter count.

32. A convolution layer produces a 55 by 55 by 96 output from a 3 channel input with an 11 by 11 kernel. Give the FLOPs, using two taps per channel.

33. A 45 by 45 by 3 feature map passes through a 3 by 3 max pool with stride 3 and no padding. Give the output dimensions.

34. An output unit has activation 0.5933 and the target is 0. Give its delta.

35. A weight is 0.40, its gradient is 0.0815, and the learning rate is 0.5. Give the updated weight.

36. Gamma is 0.25 and lambda is 0.5 for a gap of 10 time steps. Give the bound on the gradient norm and say whether it vanishes.

37. Give the sigmoid of 1.1364.

38. An image has an MSE of 4 against a reference, with 8 bit pixels. Give the PSNR in dB.

39. A classifier gives 40 true positives, 10 false positives and 20 false negatives. Give precision, recall and F1.

40. For the worked network in module 4, with outputs 0.756959 and 0.7677 and targets 0.01 and 0.99, give the total error.

---

## Section D, fill in the blanks, 8 marks

41. The derivative of the sigmoid, written in terms of its own output a, is ________.

42. Adam's second moment v accumulates the ________ of the gradient, while the first moment accumulates the gradient itself.

43. A convolution that applies one filter per input channel and then a 1 by 1 pointwise step is called a ________ convolution.

44. The term in the VAE objective that pulls the encoder distribution towards the prior is the ________ term.

45. In backpropagation through time the gradient is summed over every ________ from the loss back to the parameter.

46. The gate present in an LSTM but absent from a GRU is the ________ gate.

47. In a ResNet the connection that carries the input forward past a block is called the ________ connection.

48. A max pooling layer contains ________ learnable parameters.

---

End of paper. Do not look at the key until the ninety minutes are up and you have written an answer to every question, including the ones you guessed.
