# Module 1: Introduction to Deep Learning

## What this module is about

Deep learning is a subset of machine learning that learns its own features from raw data instead of taking hand made features as input. It contrasts the two pipelines, lists feature extraction methods, and closes with the machine learning workflow and its measures.

## Watch this, one short video

**3Blue1Brown, But what is a neural network?** https://www.youtube.com/watch?v=aircAruvnKk

The layer by layer picture, and what a weight means geometrically. Watch this first if the course has felt abstract, it takes about nineteen minutes and it makes the rest of the slides legible.

**Optional, feature extraction, traditional machine learning versus deep learning.** https://www.youtube.com/watch?v=yd6XNKqtCZA

A small channel, but it is exactly this module's framing question, why handcrafted features were replaced by learned ones.

## Definitions you must be able to state
- **Artificial intelligence**: the concept of creating machines that can learn and solve problems.
- **Machine learning**: a subset of artificial intelligence, algorithms that put intelligence into a machine by automatically learning from data.
- **Deep learning**: a subset of machine learning that uses vast volumes of data and complex algorithms to train a model, or algorithms that mimic the human brain.
- **Representation learning**: the machine is given raw data and discovers the representations needed for detection or classification.
- **Feature**: a significant piece of information extracted from data that gives a more detailed understanding.
- **Engineered feature**: a feature manually created or selected by a domain expert from knowledge of the data.
- **Learned feature**: a feature the model extracts automatically from raw data.
- **Image histogram**: a grayscale distribution showing the frequency of each gray value.
- **Co-occurrence matrix**: a matrix whose elements count pixel pairs at specific brightness levels.
- **Local binary pattern**: each neighbour of a centre pixel is encoded 1 when its value is at least the centre value, and 0 otherwise.
- **Local ternary pattern**: the same comparison with a threshold t, producing the bits 1, 0 and −1.
- **Confusion matrix**: a table of actual against predicted labels that evaluates a classifier.
- **Precision**: the percent of positive predictions that were correct.
- **Recall**: the proportion of actual positive cases correctly identified, also called sensitivity or true positive rate.
- **Specificity**: the model's ability to correctly identify negative cases.

## Formulas

$$LBP = \sum_{p=1}^{P} 2^{p-1} \times f_1(g_p - g_c)$$

P is the number of neighbouring pixels, gp the neighbour gray value, gc the centre value, and f1 returns 1 when gp is at least gc.

$$\text{Accuracy} = \frac{TP + TN}{TP + TN + FP + FN}$$

TP, TN, FP and FN are true positive, true negative, false positive and false negative.

$$\text{Precision} = \frac{TP}{TP + FP}$$

The denominator counts every predicted positive, the numerator only correct ones.

$$\text{Recall} = \frac{TP}{TP + FN}$$

The denominator counts every actual positive.

$$\text{Specificity} = \frac{TN}{TN + FP}$$

The denominator counts every actual negative.

$$1 - \text{Specificity} = \frac{FP}{FP + TN}$$

This is the false positive rate.

$$MSE = \frac{1}{n}\sum_{i=1}^{n}(P_i - A_i)^2$$

Pi is the predicted value, Ai the observed value, n the number of observations.

$$MAE = \frac{1}{n}\sum_{i=1}^{n}|P_i - A_i|$$

Same symbols as MSE, and the modulus drops the sign.

$$RMSE = \sqrt{\frac{1}{n}\sum_{i=1}^{n}(P_i - A_i)^2}$$

It is the square root of MSE, in target units.

## Worked numbers from the slides

Binary confusion matrix on 10,000 records: TP 500, FP 100, FN 400, TN 9,000. Accuracy is 9,000 plus 500 out of 10,000, so 95 percent. Precision is 500 out of 600, so 83.33 percent. Recall is 500 out of 900, so 55.55 percent. Specificity is 9,000 out of 9,100, so 98.90 percent. False positive rate is 100 out of 9,100, so 1.09 percent.

Three class matrix, rows predicted and columns actual, order cat, dog, horse: 12, 102, 93 then 112, 23, 77 then 83, 92, 17. Sensitivity for cat is 12 over 12 plus 112 plus 83, that is 12 over 207, or 0.06. Specificity for cat is 209 over 404, or 0.52. Sensitivity for dog is 23 over 217, or 0.11.

LTP on a 5 by 5 patch with t equal to 5 gives limits 4 and 14: a neighbour at 29 becomes 1, one at 1 becomes −1, and a value inside the band becomes 0.

## Comparisons and traps

| Name | Key idea | The one fact most likely to be asked |
| --- | --- | --- |
| Traditional ML | Manual feature extraction, then a classifier | Two separate stages, the human chooses features |
| Deep learning | Feature extraction and classification in one model | End to end, no manual feature stage |
| Engineered features | Hand made by domain experts | Interpretable, but slow to build and limited by human understanding |
| Learned features | Model learns representations from raw data | Less domain expertise and scales, but costly and less interpretable |

| Extractor | Key idea | 5 class and 6 class accuracy |
| --- | --- | --- |
| Histogram | Frequency of each gray value | 92.2 and 87.8, and it ignores pixel position |
| Co-occurrence | Counts of pixel pairs at given brightness levels | 88.6 and 85.0, and it needs huge memory |
| LBP | Neighbour at or above centre gives bit 1 | 94.0 and 90.0, best 5 class score |
| LTP | LBP with a threshold band | 93.4 and 91.0, best 6 class score |

## Ten likely closed-book questions
1. Place deep learning, machine learning and artificial intelligence. Answer: deep learning inside machine learning, inside artificial intelligence.
2. What single change makes deep learning end to end? Answer: the model extracts features and classifies itself.
3. Why avoid raw pixels? Answer: pixel analysis is time consuming and complicated.
4. State two limitations of a histogram. Answer: no inter pixel relationship, and two images can share one histogram.
5. State the LBP bit rule. Answer: 1 when the neighbour is at least the centre, else 0.
6. Why is co-occurrence costly? Answer: storing it needs huge memory.
7. Which extractor scored 94.0 on five classes and which 91.0 on six? Answer: LBP, then LTP.
8. With TP 500, FP 100, FN 400, TN 9000, compute accuracy and recall. Answer: 95 percent, 55.55 percent.
9. Which is false: precision uses predicted positives, recall uses actual positives, specificity uses predicted negatives? Answer: the third, specificity uses actual negatives.
10. What separates validation from test data? Answer: validation chooses hyperparameters, test gives the final unbiased estimate.

## If you only remember five things
1. Deep learning is representation learning: raw data in, learned features, one end to end model.
2. A feature is a compressed, meaningful piece of the image, and pixel comparison is too slow.
3. Histogram ignores pixel position, co-occurrence costs memory, LBP and LTP encode the neighbourhood.
4. Accuracy hides class imbalance, so precision, recall and specificity are reported.
5. Training learns parameters, validation chooses hyperparameters, test estimates final performance.