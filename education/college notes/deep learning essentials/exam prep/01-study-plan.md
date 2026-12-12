# DA302 Deep Learning Essentials: plan for Sunday

## The format, and why it changes the method

Closed book, offline. MCQ, MSQ, numericals and fill in the blanks. Nothing you write runs longer than a word or a number, so there is no essay technique to learn and no partial credit for a good method. Each type fails you in a different way, so each needs its own drill.

**MCQ** punishes vague knowledge. The wrong options are almost always the neighbouring concept, so Adagrad sits next to RMSProp, LeNet next to AlexNet, L1 next to L2. Knowing the idea is not enough. You have to know which name owns which detail.

**MSQ** punishes partial knowledge, and it is the one that quietly costs people the paper. Two or more options are correct, marking is often all or nothing, so a four option question with three right answers scores the same as a blank if you miss one. You cannot solve it by feel. Every option has to be judged on its own.

**Numericals** punish slow formula recall. A half remembered formula is worth zero and one arithmetic slip costs the whole question. A scientific calculator is allowed, so the arithmetic is fast and the risk moves entirely to picking the right formula.

**Fill in the blanks** punish fuzzy terminology. The answer is one word, so the exact term is the whole mark. Adagrad is not RMSProp. To drill these, cover the bold term in each definition on a sheet and say the term out loud before uncovering it.

All four reward the same thing: precision. Not essay writing, not reading, not volume. Precision.

## What the real proctored papers change

Two real papers are saved in `05-real-papers.md` and the numericals are worked in `06-real-papers-key.md`. Both were 24 questions and 56 marks: eight numericals at 4 marks, eight multiple-correct at 2, eight single-correct at 1.

The numericals are 32 of 56 marks, which is 57 percent of the paper.

In both saved attempts the whole numerical section was left blank. That is 32 marks given away twice, and it is a more complete explanation of a poor score than any conceptual gap. Whatever else slips tonight, the numerical section does not get skipped.

The sixteen numericals across both papers used only eight question types: convolution parameter count with and without bias, pooling parameter count under a stated assumption, convolution FLOPs, output size through a four stage pipeline, receptive field with a dilated layer, group normalisation element count, filter gradient by cross-correlation, and specificity or sensitivity from a confusion matrix. Drill those eight and you have covered the section.

That also reorders the ranking. Architecture parameter counts and convolution arithmetic are the numerical core, so modules 6, 7 and 8 carry more weight than a question count suggests.

## The method per module

Do this in this order and do not skip step 4.

1. Read the sheet once, out loud, with the formula sheet open beside it.
2. Cover the right column of every table and recite the left from memory.
3. Answer the sheet's ten questions with the answers covered.
4. Attack each definition in reverse. Take a term, then name one true property and two plausible false ones. For Adam, "uses a per parameter learning rate" is true, "uses a fixed global learning rate" is false, "combines a momentum term with a squared gradient average" is true. This is the only drill that trains MSQ directly.
5. Do every numerical on paper with a pen, then check it. Pen, not eyes.

## Where the marks are

Ranked by how much of each module can be tested and how likely it is to appear.

| Rank | Module | Why it ranks here |
|---|---|---|
| 1 | M4 Backpropagation | Numeric chain and the chain rule. Biggest single cluster of marks. |
| 2 | M6 CNN basics | Convolution arithmetic, stride, padding, receptive field. Fast numericals, easy marks, often botched. |
| 3 | M10 LSTM, GRU, attention | Gate equations and what each gate controls. Very MSQ-friendly. |
| 4 | M5 Optimization | Optimisers, L1 vs L2, dropout, activation derivatives. Large MSQ surface. |
| 5 | M9 RNN and BPTT | Vanishing and exploding gradients, why BPTT is expensive. |
| 6 | M8 Architectures | Pure recall. One table secures the whole module. |
| 7 | M7 CNN backprop and complexity | Complexity expressions and parameter counts. |
| 8 | M11 Generative models | Three losses, what each model learns, GAN failure modes. |
| 9 | M3 Gradient descent | Update rule, loss functions, effect of learning rate. |
| 10 | M2 Perceptron | Learning rule, XOR, why one layer fails. |
| 11 | M12 Applications | One fact per case study. |
| 12 | M1 Introduction | Short and conceptual. |

Ranks 1 to 5 is where the pass lives. Ranks 6 to 8 are cheap because they are almost pure recall. Ranks 11 and 12 get one read and no more.

The 200-question bank confirms this ordering and corrects it in two places. Modules 5 and 6 together carry 127 of the bank's 468 marks, more than a quarter of the paper, so they outrank module 4 on volume even though module 4's method feeds them all. And modules 11 and 12 carry no questions at all in the bank, so they drop to an optional read on Saturday if time somehow allows. See `04-bank-index.md` for the per-module question ranges.

## The schedule

Adjust the clock times to your day. Keep the order and the block lengths.

| When | What | How |
|---|---|---|
| Fri 17:00 to 18:15 | M4 backprop | Do the numeric pass with the numbers covered, twice, until the arithmetic comes without hesitation. |
| Fri 18:30 to 19:30 | M3, M5 | Tables covered and recited. Optimisers are an MSQ magnet. |
| Fri 19:45 to 21:00 | M6, M7 | Convolution dimensions and parameter counts on paper. Do ten of them. |
| Sat 09:00 to 10:30 | M9, M10 | Write the LSTM and GRU gate equations with the sheet closed. |
| Sat 10:45 to 12:00 | M8 | The architecture table. Cover the right columns. |
| Sat 12:00 to 13:00 | M1, M2 | Fast. These two should not take an hour. |
| Sat 14:00 to 15:00 | M11, M12 | Read once, then the trap list. |
| Sat 15:15 to 16:45 | Set A of the question bank, timed | Page 2 of the DA302 bank. 24 MCQ, 13 MSQ, 14 numericals, 120 marks. My own mock is the fallback if you have already used Set A. |
| Sat 17:00 to 18:30 | Mark the mock hard | Every miss goes on one page with the reason it was missed. |
| Sat 18:45 to 20:15 | Redo the misses | Same questions, then the two modules behind them. |
| Sun morning | One page only | The gap list and the formula sheet. No new material. |

If a block overruns, cut from the last block. Never cut module 4 or module 6.

## MSQ rules of thumb

Read whether the question asks for the correct statements or the incorrect ones. This is the most common way to lose an easy question.

A statement with always, never, only or exactly in it is usually false. Course material rarely earns an absolute. The exception is a definition that is genuinely exact, like the sigmoid derivative being a times one minus a.

A statement can be true and still feel irrelevant. In MSQ true is enough. Judge the statement, not whether it belongs in the answer you would have written.

Long statements carrying several clauses are traps. Every clause must be true on its own, and one false clause kills the option.

Numbers in options are usually the discriminant. If one option says 0.3592 and another says 0.3952, the question is testing arithmetic, not concept.

## Numericals to be able to do in three minutes

- One full forward pass on the module 4 network, given the weights and inputs.
- The output layer gradient for one weight, then the updated weight.
- The hidden layer delta, summing two paths back to the loss.
- Output size of a convolution given input size, kernel, stride and padding. Then the same through a pool, and through a stack of two layers.
- Parameter count of one convolution layer given kernel size, input channels, output channels and bias.
- Receptive field of a unit after several layers.
- Sigmoid derivative at a given activation value.
- Cross entropy loss for a small prediction vector.
- One gradient descent step given a loss, a weight and a learning rate.
- One LSTM gate value given the inputs and weights, pushed through the sigmoid.

A scientific calculator is allowed and the keying habits are in `03-formulas.md`. Type the sigmoid as `( 1 + SHIFT ln ( - z ) ) x⁻¹`, then take the slope from `Ans ( 1 - Ans )` so the two can never disagree. The calculator does not remove the risk, it only moves it. A misread formula still gives a confident wrong number.

## Ground rules

Keep the phone in another room. Work in 25 minute blocks with a 5 minute break.

Keep one running page of formulas and facts you got wrong. It is messy on purpose. That page is the only thing you read on Sunday morning.

If a module feels solid after one pass, move on immediately. Polishing a module you already have while another sits untouched is the standard way to fail a paper like this.

## Cloud computing

The folder `/home/laksh/Notes/education/college notes/cloud computing` is still empty. Add the slides there and the same treatment applies. Cloud is mostly names, boundaries and the service ladder, which suits MCQ and MSQ better than deep learning does, so it should convert to marks quickly. Say the word when the files are in.

## What is in this folder

- `01-study-plan.md`. This file.
- `sheets/module-01-introduction.md` through `module-12-applications.md`. One condensed sheet per module: definitions, formulas with every symbol named, the slide's own numbers carried through, comparison tables, ten questions with answers, and a five item last resort list.
- `02-traps.md`. The confusable pairs across the whole course, written for MSQ.
- `03-formulas.md`. One page. Everything a numerical can need, nothing else.
- `mock-paper.md` and `mock-answer-key.md`. 48 questions, 80 marks, 90 minutes: 20 MCQ, 8 MSQ, 12 numericals and 8 fill in the blanks, with full working in the key and a score band at the end.
- `raw/`. Plain text dumps of every deck. Use them to settle a disagreement or find a page number.
