# Mock paper answer key

Mark strictly. A question marked partly right is wrong, because that is how MSQ will be scored. Total out of 80.

## Section A, 1 mark each

1. **b, 0.5.** The derivative is a times one minus a, which peaks at a quarter when a is 0.5.
2. **b, 0.3775.** 0.15 times 0.05 is 0.0075, 0.20 times 0.10 is 0.02, plus 0.35.
3. **c, Adagrad.** It sums every squared gradient from the first step, in alpha sub t.
4. **b, the identity shortcut.** Depthwise separable belongs to MobileNet, inception to GoogLeNet.
5. **c, 448.** 3 times 3 times 3 plus 1, that is 28, times 16.
6. **c, 28.** 32 minus 5 plus 1.
7. **c, forget.** The GRU has update and reset, and ties forget to one minus update.
8. **b, m over 1 minus beta 1 to the t.** The slide prints beta 2 here, which is a slip.
9. **c, the fully connected layers.** On the module 7 network the dense layer holds about 2.1 million of 2.12 million parameters.
10. **b, softmax with cross entropy.**
11. **c, switched off entirely.** Training drops and rescales, inference does neither.
12. **a, L1.**
13. **b, 0.25.**
14. **a, 5 million.** It has roughly 22 layers and still the smallest count of the classic architectures here.
15. **b, a product of Jacobians across time steps.** Each factor is bounded, and the product shrinks or grows geometrically.
16. **c, NIQE.** BRISQUE behaves the same way. PSNR and entropy are better when higher.
17. **c, 1.**
18. **b, noise.** The autoencoder learned a code, not a distribution over codes, so an unseen code has no meaning.
19. **b, 60 million.**
20. **b, no learnable parameters.** It still costs compute, just no parameters.

## Section B, 2 marks each, all or nothing

21. **a and b.** Hidden delta sums one term per path and is scaled by the sigmoid slope. It depends on both output units, so c is false, and the learning rate only scales the update, not the delta, so d is false.
22. **a, b and c.** Adam's step shrinks as the accumulated squared gradient grows, so d is backwards.
23. **a, b and c.** Dropout is off at inference, so d is false.
24. **a, b and c.** Pooling has no learnable parameters, so d is false.
25. **a, c and d.** The GRU has a single state, so b is false.
26. **a, b and c.** A larger learning rate makes vanishing worse, so d is false.
27. **a, b and c.** The generator wants the discriminator to output high for fakes, not low, so d is false. That is the whole point of the minimax.
28. **a, b and c.** Inference uses running averages, never the batch, so d is false.

## Section C, 3 marks each

29. **55.** 227 minus 11 is 216, divided by 4 is 54, plus 1.
30. **12,832.** 5 times 5 times 16 plus 1, that is 401, times 32.
31. **5,130.** 512 times 10 plus 10.
32. **210,830,400 FLOPs, about 2.11 times 10 to the 8.** 55 times 55 times 96 times the bracket, where the bracket is 2 times 11 times 11 times 3, that is 726.
33. **15 by 15 by 3.** 45 divided by 3, with depth unchanged. Pooling never changes the channel count.
34. **0.1432.** Minus the residual, that is minus (0 minus 0.5933), times 0.5933 times 0.4067.
35. **0.3593.** 0.40 minus 0.5 times 0.0815, which is 0.40 minus 0.04075.
36. **About 9.3 times 10 to the minus 10, so it vanishes.** 0.125 to the tenth power. Any value clearly below one to a large power is the vanish case.
37. **0.7570.** 1 over 1 plus e to the minus 1.1364. On the calculator, 1 plus SHIFT ln of minus 1.1364, then the inverse key.
38. **42.11 dB.** 255 squared is 65,025, divided by 4 is 16,256.25, and 10 log base 10 of that.
39. **Precision 0.800, recall 0.667, F1 0.727.** Precision is 40 over 50, recall 40 over 60, and F1 is twice their product over their sum.
40. **0.3037.** Half of (0.01 minus 0.756959) squared is 0.2790, half of (0.99 minus 0.7677) squared is 0.0247, and the sum is 0.3037.

## Section D, 1 mark each

41. **a times one minus a.**
42. **square**, meaning the squared gradient. The first moment accumulates the raw gradient.
43. **depthwise separable.**
44. **KL divergence**, or just KL.
45. **path**, or time step. The mark is for saying it is summed over all of them.
46. **forget.**
47. **identity** or skip. Either is accepted.
48. **zero**, or none.

## How to read your score

Below 40 means the pass is not secure and Saturday's plan needs the ranking at the top of the study plan, not the order.

40 to 55 is a likely pass with the gap list worked hard on Saturday night.

Above 55 with an hour to spare means spend Sunday morning on the formula sheet only, and do not reopen the slides.

Count your section B separately. If most of your losses sit in B, your recall is fine and your precision is not. That is fixed by the near-miss tables in `02-traps.md`, one column covered, recited aloud. If most of your losses sit in C, the fix is mechanical, so redo every numerical in the formula sheet with the numbers covered.
