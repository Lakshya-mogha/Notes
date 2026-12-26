---
tags: [project, video, super-resolution, roadmap]
status: level 0, started Dec 2026
---

# Real-time video upscaling: roadmap from zero to mastery

Goal: be able to design, train, profile and ship a real-time video upscaler, and reason about the tradeoffs when someone changes the constraints.

Laptop: RTX 3050 6GB (CUDA, TensorRT, WebGPU in Chrome on Linux), Intel UHD alongside. 6GB is enough for every phase if models stay small and frames are tiled. Measure sustained fps over minutes, not the first second, because it throttles.

How to use this note: tick the checkbox under a phase when its "Done when" line passes. Videos sit inside each phase; the first one in a list is the starting pick. All links were checked on 24 December 2026. Watch a video when the phase needs it, not earlier.

## Where the folder stands today

- `notes.md` is empty (it is your results log), `Tasks.md` board is empty (it is for tasks).
- `reseach papers/super resolution for single image.pdf` is actually FSRCNN (Dong et al. 2016, arXiv:1608.00367, "Accelerating the Super-Resolution Convolutional Neural Network").
- `todo.md` has 7 items (websr, Anime4K-WebGPU, BasicVSR++, NVIDIA VSR docs, the MDPI redundancy-aware paper, StreamSR paper, Demuxed talk, web.dev case study). All real. All of them sit in phase 3 to 6.
- `phase0_baseline.py` is the measuring script for phase 0. Run it as is; changing it comes later.
- Nothing covers phase 0 to 2 yet: no measurement, no classical basis, no training a model. That gap is why the list feels like a wall.

## The ladder

Six phases. Each phase ends with one runnable artifact and a number. A phase is done when you can answer the checkpoint without notes.

### Phase 0: Make video visible (about 1 week)

- [ ] Phase 0 complete

What to understand: a video is frames plus timestamps. Pixels are usually YUV 4:2:0 at 8 bit, not RGB. A codec removes high frequencies before you ever see the frame: 8x8 and 16x16 blocks, ringing around edges, banding in gradients. There are two problems pretending to be one: upscaling a clean bicubic-downscaled frame (academic benchmark) and upscaling a compressed frame (real streaming).

Watch, in this order:

- [How Video Compression Works](https://www.youtube.com/watch?v=QoZ8pccsYo4) by Leo Isikdogan. Start here. Blocks, quantization, why the high frequencies are gone.
- [Videos are NOT stored in RGB - YUV vs RGB](https://www.youtube.com/watch?v=kOcmYxylP5g) by Tony Tascioglu. Why chroma is 4:2:0 and what that costs.
- [FFmpeg Tutorial for Beginners](https://www.youtube.com/watch?v=4SduPbaX77Y) by CodeLucky. Enough ffmpeg for the build below.
- [Video Coding Basics - How is this so efficient?](https://www.youtube.com/watch?v=LDeL7-49qm4) by Christian Feldmann. Optional, deeper on prediction, transforms and entropy coding.

Build it, step by step. ffmpeg 9.1 and uv 0.13 are already on your laptop, so nothing to install for this phase.

1. Make the working folder and get a source clip. Any real 1080p clip works best, named `source_1080p.mp4` inside `phase0/`. Real footage separates the methods; a test pattern mostly proves the pipeline runs. If you have no clip handy, generate a synthetic one with the second line.
```
cd "/home/laksh/Notes/projects/real time video upscalling"
mkdir -p phase0 && cd phase0
ffmpeg -y -f lavfi -i testsrc2=size=1920x1080:rate=30:duration=4 -pix_fmt yuv420p -c:v libx264 -crf 12 source_1080p.mp4
```
2. Cut three half-size 540p versions from the source:
```
ffmpeg -y -i source_1080p.mp4 -vf scale=960:540:flags=bicubic -pix_fmt yuv420p -c:v libx264 -crf 12 540p_clean.mp4
ffmpeg -y -i source_1080p.mp4 -vf scale=960:540:flags=bicubic -pix_fmt yuv420p -c:v libx264 -crf 23 540p_crf23.mp4
ffmpeg -y -i source_1080p.mp4 -vf scale=960:540:flags=bicubic -pix_fmt yuv420p -c:v libx264 -crf 35 540p_crf35.mp4
```

`-vf scale=960:540:flags=bicubic` halves the frame with bicubic. `-crf` is the quality knob: 12 is nearly clean, 23 is typical streaming, 35 is visibly blocky. `-pix_fmt yuv420p` is the layout players expect.

3. Run the measuring script. It sits one folder up, in the project root:

```
uv run --with opencv-python-headless --with numpy python ../phase0_baseline.py
```

The first run downloads about 75 MB and takes a minute. uv keeps it in a throwaway environment; nothing global is installed.

4. Read the output. One line per clip and method: milliseconds per frame and PSNR in dB. The milliseconds include decoding the video, so it is decode plus resize on the CPU, not resize alone. PSNR compares every upscaled frame with the matching clean 1080p frame. Reference numbers on this laptop for 540p to 1080p: about 1.1 ms bilinear, 1.3 ms bicubic, 5.6 ms Lanczos. With a `testsrc2` source the PSNR column comes out flat across methods because synthetic patterns are easy.

5. Paste the table at the top of `notes.md` with the date and clip names. From now on that file is your log: date, config, numbers.

Done when: the table is in `notes.md`, and you can say in one sentence where the milliseconds go and why the crf 35 column scores lower PSNR (the codec removed detail before your upscaler saw the frame, and a bigger resize kernel cannot invent it back).

### Phase 1: Classical SR, the inverse problem (1 to 2 weeks)

- [ ] Phase 1 complete

What to understand: sampling and aliasing. Interpolation kernels: bilinear, bicubic, Lanczos, what each does in frequency terms. SR is ill-posed: many high-res images map to the same low-res one, so every method needs a prior. Multi-frame shift-and-add (Irani and Peleg 1991): sub-pixel shifts between frames supply the missing constraints. Example-based SR (Freeman et al. 2002) and sparse coding (Yang et al. 2010) as the bridge into deep learning.

Watch:

- [Super-Resolution: Computational and Deep Learning-Based Approaches](https://www.youtube.com/watch?v=czlEG-QkKRI) by Rochester IS&T. Lecture covering classical multi-frame SR through deep learning. Closest thing to this phase in one video.
- [Why Is Art Blurry: Resampling](https://www.youtube.com/watch?v=sm90tWzAc_U) by Crowne Prince. Visual comparison of nearest, bilinear, bicubic, Lanczos. Ignore the art framing and watch the kernels.
- [Lanczos resampling](https://www.youtube.com/watch?v=wnbGCI3q6L0) by Audiopedia. Dry encyclopedia read of the math. Skip unless you want the formula aloud.

Build: hand-write bicubic and Lanczos in numpy, match OpenCV within 0.1 dB. Then a toy multi-frame SR: take 4 frames of a synthetic pattern shifted by fractional pixels, reconstruct a 2x image, compare to single-frame bicubic.

Done when: the shift-and-add toy visibly beats bicubic and scores higher PSNR, and you can say in one sentence what extra frames give you (new constraints, not new information).

### Phase 2: Deep single-image SR, trained by you (3 to 5 weeks)

- [ ] Phase 2 complete

What to understand: conv arithmetic and receptive field. ESPCN pixel shuffle for fast upsampling. FSRCNN hourglass, which is the PDF already in the folder. Residual stacks in EDSR and channel attention in RCAN. Losses: L1, VGG perceptual loss, GAN loss, LPIPS. Why PSNR rewards blur and why perceptual models score worse PSNR. Degradation modeling (Real-ESRGAN: blur, noise, resize, JPEG and video compression in the training pipeline), the difference between a demo and something that works on real footage. Datasets: DIV2K for clean pairs.

Watch:

- [How Super Resolution Works](https://www.youtube.com/watch?v=KULkSwLk62I) by Leo Isikdogan. The idea before you train anything.
- [Super-Resolution Convolutional Neural Network, Lecture 33 (Part 1)](https://www.youtube.com/watch?v=s0i12tUcCb0) by Maziar Raissi. SRCNN explained properly, layer by layer.
- [Implementing SRCNN in Python using Keras](https://www.youtube.com/watch?v=UYFS0ZbbhCg) by AdiTOSH. Code companion. Write yours in PyTorch and actually train it.
- [A brief introduction to Real-ESRGAN](https://www.youtube.com/watch?v=fxHWoDSSvSc) by Xintao Wang, the author. Degradation modeling and why real footage needs it.
- [ESRGAN Paper Walkthrough](https://www.youtube.com/watch?v=qwYOlXRdADI) by Aladdin Persson. Perceptual and GAN losses with code.
- [Transposed Convolutions Explained](https://www.youtube.com/watch?v=xoAv6D05j7g) by Johannes Frey. Upsampling layers, pairs with pixel shuffle.
- [This AI makes blurry faces look 8 times sharper! SwinIR](https://www.youtube.com/watch?v=GFm3RfrtDoU) by What's AI. Transformer-based SR, the other branch of the family.

Build: train FSRCNN or ESPCN at x2 on 128x128 DIV2K patches. First on bicubic pairs, then fine-tune on compressed pairs built from your phase 0 clips. Evaluate on held-out frames. Export ONNX and run it with onnxruntime on the GPU.

Done when: your model beats bicubic on your own crf 35 clip in PSNR and to your eyes, you have a training curve you can read, and you can explain why the GAN variant looks sharper while scoring lower PSNR.

### Phase 3: Video, flicker and temporal alignment (3 to 5 weeks)

- [ ] Phase 3 complete

What to understand: frame-by-frame upscaling flickers and crawls because each frame is reconstructed independently and small errors jump around. Alignment: flow-based warping (VESPCN 2017, FRVSR 2018), deformable convolution (EDVR 2019), recurrent propagation (BasicVSR 2021, BasicVSR++ 2022). Why BasicVSR++'s bidirectional pass is unusable live: it needs future frames. RealBasicVSR for real compression. Temporal metrics: warping error (tOF) between consecutive SR frames.

Watch:

- [BasicVSR++: Improving Video Super-Resolution with Enhanced Propagation and Alignment](https://www.youtube.com/watch?v=iIDml09CUc4) by Kelvin Chan. Paper walkthrough. It is in your todo.md and will make sense after phase 2.
- [Optical Flow](https://www.youtube.com/watch?v=5AUypv5BNbI) by Computerphile. Motion estimation, the basis of every warping method.
- [Upscale-A-Video: Temporal-Consistent Diffusion Model for Video Super-Resolution](https://www.youtube.com/watch?v=b9J3lqiKnLM) by Shangchen Zhou (CVPR 2024). The diffusion route for video, and why it is offline.
- [Stream-DiffVSR: Low-Latency Video SR](https://www.youtube.com/watch?v=M_CNGkAfTQg) by AI Research Roundup. Optional, frontier.

Build: run the phase 2 model on a clip and measure flicker. Add one temporal mechanism. The smallest honest version is a small flow net (SpyNet, or a downsized RAFT) warping the previous frame's features or output into the current frame, then fusing. Fine-tune the model with that in the loop if you can.

Done when: the flicker number drops measurably, you can state what it cost in ms/frame, and you can explain why bidirectional propagation cannot meet a live budget.

### Phase 4: Real-time engineering, the part that decides everything (4 to 6 weeks)

- [ ] Phase 4 complete

What to understand: frame budget (33 ms at 30 fps, 16.6 ms at 60 fps). Latency vs throughput. Every pipeline stage and its cost: hardware decode (NVDEC), upload to GPU, inference, present or encode (NVENC). Most SR nets are memory-bandwidth bound, not FLOP bound, so count bytes moved per layer. Profiling with torch profiler and Nsight Systems. Tiling with overlap to fit memory and avoid seams. Batching frames cuts throughput cost but adds latency. FP16 and INT8 quantization (PTQ first, QAT when accuracy drops). Distillation and pruning. TensorRT. Adaptive quality: fall back to a cheaper path when frame time spikes. Thermal throttling on a laptop.

Watch:

- [How Meta Deployed Video Super Resolution at Scale](https://www.youtube.com/watch?v=9LgKq4Mvjaw) by Ryan Lei, Meta (@Scale). Production constraints, the closest single match to this phase.
- [Ffmpeg Nvidia Hardware Acceleration Tutorial | NVENC](https://www.youtube.com/watch?v=p2bSncTm4qw) by Chalkrivet Software. GPU decode and encode and the flags that turn them on.
- [Deploy AI Models Faster on RTX PCs with TensorRT](https://www.youtube.com/watch?v=eun4_3fde_E) by NVIDIA Developer. ONNX to TensorRT engine on your 3050.
- [Quantization of Neural Networks, High Accuracy at Low Precision](https://www.youtube.com/watch?v=DhHyshhc1lY) by Hailo Edge AI. INT8 concepts.
- [From FP32 to INT8: Post-Training Quantization Explained in PyTorch](https://www.youtube.com/watch?v=7a8b6hgOjgc) by MLWorks. The hands-on version.
- [Intro to NVIDIA Nsight Systems](https://www.youtube.com/watch?v=dUDGO66IadU) by NVIDIA Developer. Profiling, where the milliseconds go.
- [A very short intro to the Roofline model](https://www.youtube.com/watch?v=IrkNZG8MJ64) by NHR@FAU. Why memory bandwidth is the real limit.

Build: headless pipeline, 1080p H.264 file in, GPU decode, TensorRT engine, H.264 out, sustained 30+ fps. Profile table splitting ms by stage, p50 and p95 frame time over a 5 minute run.

Done when: sustained 30 fps at 1080p with a written breakdown, you can name the bottleneck, and you can predict the next 20% speedup before trying it.

### Phase 5: Browser path, WebGPU and WebCodecs (3 to 5 weeks)

- [ ] Phase 5 complete

What to understand: WGSL compute shaders, mapping one conv layer to a shader (workgroup tile, shared memory, output tiling), multi-pass shader structure (denoise, deblur, upscale) as in Anime4K-WebGPU. WebCodecs VideoDecoder and VideoFrame into a GPU texture without a CPU round trip. Command encoding overhead, which is a real part of a 16 ms budget. Presenting to canvas without copies.

Watch:

- [Real-Time Video Super Resolution for Live Streaming with WebGPU](https://www.youtube.com/watch?v=AX8pJgjF4t8) by Demuxed (John Bartos and James Hurley). Your todo item; it is on YouTube.
- [Real-time video upscaling using CNNs and WebGPU](https://www.youtube.com/watch?v=CozLYpZ5i1c) by Chrome for Developers. The team behind websr and the web.dev case study.
- [WebGPU Compute Shaders in the Browser: A Practical Intro](https://www.youtube.com/watch?v=rQU39ZkE2WQ) by chamomille. WGSL compute from scratch.
- [WebGPU (1): Set up Development Environment](https://www.youtube.com/watch?v=-hXtt4ioH5A) by Practical Programming with Dr. Xu. Series start if the intro is too fast.
- [WebCodecs open a new chapter in Web audio and video](https://www.youtube.com/watch?v=j9H-RNdFtT0) by W3C. What the API is for.
- [Real-time video processing with WebCodecs and Streams](https://www.youtube.com/watch?v=bEP5VrMtGaE) by W3C. The real-time pipeline view.

Build: a page that takes a webcam or `<video>` element, upscales 2x in Chrome at 30 fps on the 3050, with an FPS and frame-time readout and a model on/off toggle. Start by running websr unchanged, then replace one layer with your own WGSL kernel.

Done when: 720p to 1080p at 30+ fps sustained in Chrome, and you can say where each millisecond goes. Reference code for this phase: `sb2702/websr` (its training module and shader generator), `Anime4K-WebGPU`.

### Phase 6: Mastery: judgment, frontier, product (ongoing)

- [ ] Phase 6 complete

Read the streaming work now, it will make sense: the MDPI redundancy-aware inference paper, the StreamSR benchmarking and fine-tuning paper, and NVIDIA RTX Video Super Resolution docs (one network removing compression artifacts while recovering fine detail such as hair, text, fabric). Diffusion SR (SUPIR, OSEDiff) and why it is not real-time on 6GB yet. Domains that break models: UI text, anime and flat shading, HDR, film grain, already-sharp content that gets over-sharpened. Licensing: Real-ESRGAN (BSD-3-Clause), codec patent pools, NVIDIA SDK terms.

Watch:

- [Understanding graphics upscalers like DLSS and FSR](https://www.youtube.com/watch?v=AVd3ds5U2xc) by Techquickie. The consumer version of the problem, useful for calibrating expectations.
- [RTX Video Playback Enhancements | Super Resolution and HDR](https://www.youtube.com/watch?v=6HFsJ36iuGw) by MSI USA. What NVIDIA's product looks like on real content.
- [Lecture 17 - Image Super-Resolution via Iterative Refinement](https://www.youtube.com/watch?v=DJpjPVksc1A) by UCF CRCV. Diffusion SR (SR3), the offline frontier.
- [Upscaling Explained: DLSS vs XeSS vs FSR & More](https://www.youtube.com/watch?v=Chpb3yNypxY) by PCWorld. Optional, more consumer comparison.

Mastery evidence, pick at least one:

- Take an unseen VSR paper and estimate real-time feasibility from FLOPs, memory traffic, receptive field and lookahead before running any code. Then check.
- Take a constraint sheet ("720p30 live, 100 ms glass to glass, mid laptop, no server") and deliver a working design with numbers.
- Reproduce a paper's numbers on your own test set, or get a stated fps gain on a known model and explain the win.

## Mapping the current todo.md

| Item in todo.md | Belongs to |
| --- | --- |
| sb2702/websr | Phase 5 |
| Anime4K-WebGPU | Phase 5 |
| BasicVSR and BasicVSR++ | Phase 3 |
| NVIDIA RTX VSR docs | Phase 6 (concepts feed phase 4) |
| MDPI spatio-temporal and redundancy-aware inference | Phase 6 (after phase 3) |
| StreamSR benchmarking paper | Phase 6 |
| Demuxed WebGPU talk | Phase 5 |
| web.dev WebGPU + WebCodecs case study | Phase 5 |
| FSRCNN PDF already in the folder | Phase 2 |

## Start this week

1. Watch the first two phase 0 videos, then run the ffmpeg lines and `phase0_baseline.py` exactly as written in phase 0.
2. Put the resulting table at the top of `notes.md`.
3. Then open the FSRCNN PDF, not before.

## Rules for the path

- Every phase ends with a number, not a summary.
- Do not read a paper before the build that needs it. That is why the todo list felt stuck.
- One test clip set, forever. Every model is judged on the same frames.
- `notes.md` is the log: date, model, clip, ms/frame, PSNR, LPIPS, flicker. The board is for tasks, the note is for results.

## Channels worth following

- Leo Isikdogan: video and image processing from first principles, compression and SR included.
- Two Minute Papers: awareness of new SR work. Watch for names, then read the paper.
- Aladdin Persson: paper walkthroughs with working code.
- NVIDIA Developer and Chrome for Developers: the deployment halves of the path.

Rough time at 8 to 10 hours a week: phases 0 to 5 around 6 to 8 months. Full time: about 3 months.
