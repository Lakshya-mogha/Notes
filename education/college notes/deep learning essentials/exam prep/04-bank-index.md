# The question banks: what they are and how to use them

## What you actually handed me

Two 200-question banks, each with an answer key and worked solutions. DA302 is 58 pages, 468 marks. DA301 is 66 pages, 580 marks, split into 10 sets of 20.

They are structured like real papers, not like flashcards. That makes them the most valuable thing in this folder, more valuable than my mock, because the wording is closer to what you will see and the marks are allocated the way an examiner allocates them.

## DA302 question map

Every question carries a tag like `[4 marks | Hard | M4]`, and they run in module order inside each section. So after you finish a module sheet you can go straight to that module's block.

| Module | MCQ | MSQ | Numerical | Questions | Marks |
|---|---|---|---|---|---|
| M1 Introduction | Q1 to Q6 | Q97 to Q98 | Q147 to Q148 | 10 | 18 |
| M2 MP neuron and perceptron | Q7 to Q16 | Q99 to Q102 | Q149 to Q152 | 18 | 40 |
| M3 Gradient descent and FFN | Q17 to Q26 | Q103 to Q107 | Q153 to Q159 | 22 | 54 |
| M4 Backpropagation | Q27 to Q35 | Q108 to Q111 | Q160 to Q166 | 20 | 51 |
| M5 Optimisers and regularisation | Q36 to Q47 | Q112 to Q118 | Q167 to Q173 | 26 | 62 |
| M6 CNN building blocks | Q48 to Q58 | Q119 to Q125 | Q174 to Q181 | 26 | 65 |
| M7 CNN backprop and FLOPs | Q59 to Q64 | Q126 to Q128 | Q182 to Q186 | 14 | 34 |
| M8 Architectures | Q65 to Q75 | Q129 to Q133 | Q187 to Q190 | 20 | 39 |
| M9 RNN and BPTT | Q76 to Q84 | Q134 to Q140 | Q191 to Q196 | 22 | 55 |
| M10 LSTM, GRU, attention | Q85 to Q96 | Q141 to Q146 | Q197 to Q200 | 22 | 50 |

Two things fall out of that table.

**There are no questions on modules 11 and 12.** Generative models and applications carry zero marks in this bank. That matches where I ranked them, and it means Saturday night should not go anywhere near them.

**Modules 5 and 6 together are 127 marks, more than a quarter of the paper.** Module 4 is only 51. That reorders tonight: do module 4 first because the numeric method recurs everywhere, but modules 5 and 6 are where the volume is, and they get the second and third slots, not Saturday.

**Numericals are 39% of the marks.** 54 questions worth 184 plus 64, and they are the section where a wrong formula costs the whole question. This is the section to over-practise.

## The conventions the bank states

The bank lists these on page 1 and they are the kind of thing that decides a question where two answers both look defensible. Where the bank and the slides disagree, follow the slides, but know that a question may be written the bank's way.

Convolution is treated as cross-correlation, with no kernel flip.

Output size is floor of, input minus filter plus twice padding, all over stride, plus one. The floor matters when the division does not come out whole.

Effective kernel is dilation times filter minus one, plus one.

Parameters are filter squared times input channels plus one, all times output channels.

Receptive field is the previous field plus effective kernel minus one, times the previous jump. Jump multiplies by stride.

FLOPs for a convolution are output height times width times output channels times twice kernel height times kernel width times input channels. For a fully connected layer it is twice inputs times outputs. MACs are half the FLOPs.

L2 penalty is lambda times the squared norm with no half in front, so the gradient carries a factor of two.

Dropout is inverted: scale by one over one minus p during training, and do nothing at test time.

Momentum is u equals gamma times the previous u plus eta times the gradient, and the weight moves by minus u. Nesterov evaluates the gradient at the lookahead point, weight minus gamma u.

The MP neuron fires when no inhibitory input is one and the excitatory sum is at least theta. The perceptron uses an augmented input of one with w0 equal to minus theta, and fires when the dot product is at least zero.

MSQ is all or nothing. Two mistakes and the whole question is gone, so if you are unsure between three options and four, the two-mark version is usually the safer attempt than the four-mark one.

## How to use them in the time left

Do not attempt 200 questions. At four minutes each a full bank is more than thirteen hours, and you have two subjects.

Use them as the primary drill and the sheets as the reference. The loop is: attempt a module's block cold, mark it from Part 2, then open the sheet section for every question you missed, then re-attempt only those. That is faster than reading a sheet first, and it tells you what you actually do not know.

Suggested order, by marks per hour rather than by question number.

Friday evening, module 4 first because the method recurs in modules 5, 6 and 7. Do Q160 to Q166, then Q108 to Q111, then Q27 to Q35.

Saturday morning, modules 5 and 6, which are the two heaviest blocks. Q167 to Q181 covers the numericals and is 16 questions, so it is a real sitting.

Saturday early afternoon, modules 9 and 10 and 3. These are equation-heavy and MSQ-friendly, so do the MSQ blocks first.

Saturday late afternoon, a full timed sitting. Use Set A from page 2, which is 24 MCQ, 13 MSQ and 14 numericals for 120 marks and touches all ten modules. Ninety minutes.

Saturday evening, mark it and list every miss. Then modules 2, 7 and 8, which are the remainder.

Sunday morning, the gap list and the formula sheet only.

## The cloud bank is shaped differently

Ten sets of 20, 58 marks each. Sets 1 to 5 cover weeks 1 to 4, so networks, cloud basics, deployment models and distributed computing. Sets 6 to 10 cover weeks 5 to 9, so virtualization, architectures, economics, applications and IoT.

Each set is 11 single-correct at 2 marks, 7 multiple-correct or match at 4 marks, and 2 numerical at 4 marks. The first 18 questions of any set are exactly a 50-mark blueprint, so one set is a realistic short sitting.

The gap to be aware of: weeks 11 and 12, cloud security, are barely represented in the bank's block structure. Your slides have a full 63 slide deck on security. So read the security sheet, but expect to mark yourself on that from the sheet rather than from the bank.

Two sets per sitting is a good pace, and sets 1 and 6 in one sitting gets you both blocks in 70 minutes.
