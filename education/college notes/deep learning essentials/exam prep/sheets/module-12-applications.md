# Module 12: Applications of deep learning

## What this module is about

Six case studies show a deep network solving a real task. Each is filed by task type, model and dataset.

## Watch this, one short video

**rupert ai, The U-Net explained in 10 minutes.** https://www.youtube.com/watch?v=NhdzGfB1q74

Only for the segmentation case, which is the one application here with a mechanism worth understanding.

This module is a list of case studies and the bank asks nothing from it. Do not spend more than this one video on it.

## Definitions you must be able to state

- **Emotion classification**: assigning an image to an emotion category from facial cues.
- **Dynamic image**: one RGB image that holds the spatial and temporal information of a whole video sequence.
- **Deepfake**: synthetic media made with deep generative models to look realistic.
- **Within-database scenario**: training and test forgeries come from the same synthesis algorithm.
- **Cross-database scenario**: training and test forgeries come from different algorithms.
- **Central difference convolution**: a convolution that contrasts a pixel with its neighbours, exposing texture difference.
- **Moving object segmentation**: pixel wise separation of moving foreground from a static background.
- **Underwater image enhancement**: correcting colour and visibility lost to absorption and scattering.

## Formulas

$$PSNR = 10\log_{10}\frac{MAX_I^2}{MSE}$$

$MAX_I$ is the maximum pixel value, 255 for an 8 bit image, and MSE is the mean squared error against the ground truth.

$$SSIM = \frac{(2\mu_x\mu_y + C_1)(2\sigma_{xy} + C_2)}{(\mu_x^2 + \mu_y^2 + C_1)(\sigma_x^2 + \sigma_y^2 + C_2)}$$

$\mu_x$ and $\mu_y$ are mean intensities, $\sigma_x$ and $\sigma_y$ are variances, $\sigma_{xy}$ is the covariance, and $C_1$ and $C_2$ are stabilising constants. A value of 1 means identical, 0 means very different.

$$Precision = \frac{TP}{TP + FP}, \qquad Recall = \frac{TP}{TP + FN}, \qquad F = \frac{2 \cdot Precision \cdot Recall}{Precision + Recall}$$

$TP$, $FP$ and $FN$ are true positives, false positives and false negatives, and $F$ is their harmonic mean.

$$L_{Total} = L_{SR} + \lambda_1 L_{Diag} + \lambda_2 L_{Attn}$$

$L_{SR}$ is the pixel wise loss between the super resolved image and ground truth, $L_{Diag}$ is cross entropy over classes, $L_{Attn}$ is the squared gap between the two attention maps, and the lambdas balance them.

## Worked numbers from the slides

- LEARNet scores 80.62 on CASME-I, 76.57 on CASME-II and 76.33 on CASME2, against ResNet at 76.39, 74.49 and 74.48. It has 14 layers and 1.8 million parameters against 138 million for VGG-16.
- CASME-I has 195 clips at 60 fps from 35 participants, CASME-II about 247 samples from 26 people at 200 fps, CASME2 206 sequences from 22 subjects, SMIC 164 clips at 100 fps.
- Celeb-DF-v2 has 590 original and 5639 manipulated videos over 62 celebrities, FaceForensics++ 1000 original and 3000 manipulated videos over 28 subjects, DeeperForensics 60000 videos split 50000 and 10000. MTD-Net uses Adam at 0.001, cosine schedule, batch 64 and about 50 epochs on cross entropy.
- Medical super resolution on ADNI-MRI gives PSNR 32.42 and SSIM 0.9290 for plain SR, rising to 35.56 and 0.9595 with all modules. ADNI-PET reaches 33.89 and 0.9487, Demented-MRI 30.69 and 0.9567, on an 8:1:1 split.
- CDnet-2014 has 53 videos at 360 by 240 with 1000 to 10000 frames, DAVIS-2016 has 50 videos at 854 by 480 with 50 to 200 frames.
- Multi-weather baseline scores 26.49 PSNR and 0.887 SSIM on ORD, 28.63 and 0.921 on SOTS, 28.32 and 0.879 on CSD. The full model scores 31.24 and 0.951, 36.26 and 0.987, 32.95 and 0.940, with 7500 synthetic pairs per domain.
- UIEB has 950 images, 890 with ground truth and 60 without, and UIEBD test has 177 pairs. UCCS has 400 images, SQUID 57, U45 45, RUIE 2070 training and 676 test.

## Comparisons and traps

| Application | Task type | Model |
|---|---|---|
| Emotion classification | classification | LEARNet, lateral accretive hybrid network on dynamic images |
| Image deepfake detection | detection | MTD-Net, multi scale texture difference and central difference convolution |
| Medical image analysis | restoration and enhancement with classification | diagnosis guided attention super resolution plus a ResNet50 diagnosis network |
| Moving object segmentation | segmentation | deep CNN background subtraction, patch wise |
| Multi-weather image restoration | restoration | domain translation with progressive multi domain deformable alignment and cascaded multi head attention |
| Underwater image enhancement | enhancement | twin adversarial contrastive learning with task aware feedback |

- PSNR is pixel level fidelity, SSIM is perceptual similarity and tracks human judgement better.
- No-reference scores do not always favour the proposed model.
- Deepfake detection is binary classification in implementation, but the module calls it detection since the goal is spotting forgeries.
- Accuracy is used on FaceForensics++ and DeeperForensics, AUC on Celeb-DF and DFDC, while segmentation uses precision, recall and F-measure.

## Ten likely closed-book questions

1. What is a dynamic image and why does LEARNet use one?
Answer: one RGB image carrying the spatial and temporal information of a whole clip, so motion is read at once.
Reason: the dynamic imaging slide.

2. What does LEARNet stand for and what does it do?
Answer: Lateral Accretive Hybrid network, which spots micro level involuntary expression changes and classifies them.
Reason: the proposed method slide.

3. Which task type is deepfake detection and which metrics does MTD-Net report?
Answer: detection, reported as accuracy on FaceForensics++ and DeeperForensics and AUC on Celeb-DF and DFDC.
Reason: the evaluation slide.

4. What three components make up the MTD-Net approach?
Answer: a multi scale texture difference model, central difference convolution and spatial pyramid pooling.
Reason: the approach slide.

5. What are the two subnetworks of the medical model and what links them?
Answer: a super resolution network and a diagnosis network, linked by diagnosis guided attention.
Reason: the architecture slide.

6. Why does the SR network use deformable convolution?
Answer: to capture irregular shaped regions of interest that are common in medical images.
Reason: the architecture slide says so.

7. What does the attention loss enforce?
Answer: similarity between the SR and diagnosis attention maps, so SR looks where diagnosis looks.
Reason: the loss definition.

8. How does the segmentation method separate foreground from background?
Answer: it averages frames into a background image, then feeds frame and background patch wise to a CNN trained with cross entropy.
Reason: the two step approach.

9. What is the core idea of the multi-weather model?
Answer: translate the degraded image into haze, rain and snow domains, then align and merge them in one restoration generator.
Reason: the solution overview.

10. Why is the underwater method called twin adversarial contrastive?
Answer: it runs two closed loops, forward enhancement and backward degradation, each with its own discriminator, plus a contrastive prior.
Reason: the framework description.

## If you only remember five things

1. Six case studies map to classification, detection, segmentation, restoration and enhancement.
2. LEARNet compresses a clip into one dynamic image and reaches 80.62 on CASME-I.
3. MTD-Net detects deepfakes from multi scale texture difference and reports accuracy plus AUC.
4. The medical model couples super resolution with a diagnosis network through attention.
5. Weather and underwater work each use one unified model, with domain translation or twin adversarial loops.
