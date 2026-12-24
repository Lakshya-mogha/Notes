"""Phase 0 baseline: upscale three 540p clips to 1080p and measure speed and PSNR."""
import time
import cv2
import numpy as np

CLEAN = "source_1080p.mp4"
CLIPS = {"clean_540p": "540p_clean.mp4", "crf23": "540p_crf23.mp4", "crf35": "540p_crf35.mp4"}
METHODS = {"bilinear": cv2.INTER_LINEAR, "bicubic": cv2.INTER_CUBIC, "lanczos": cv2.INTER_LANCZOS4}


def frames(path):
    cap = cv2.VideoCapture(path)
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        yield frame
    cap.release()


def psnr(a, b):
    mse = np.mean((a.astype(np.float32) - b.astype(np.float32)) ** 2)
    return float("inf") if mse == 0 else float(10 * np.log10(255.0 ** 2 / mse))


def run():
    print(f"{'clip':12s} {'method':9s} {'ms/frame':>9s} {'PSNR dB':>8s}")
    for clip_name, clip_path in CLIPS.items():
        scores = {m: [] for m in METHODS}
        for frame, ref in zip(frames(clip_path), frames(CLEAN)):
            h, w = ref.shape[:2]
            for m, flag in METHODS.items():
                scores[m].append(psnr(cv2.resize(frame, (w, h), interpolation=flag), ref))
        for m, flag in METHODS.items():
            t0 = time.perf_counter()
            n = 0
            for frame in frames(clip_path):
                h, w = frame.shape[0] * 2, frame.shape[1] * 2
                cv2.resize(frame, (w, h), interpolation=flag)
                n += 1
            ms = (time.perf_counter() - t0) * 1000 / n
            print(f"{clip_name:12s} {m:9s} {ms:9.2f} {np.mean(scores[m]):8.2f}")


if __name__ == "__main__":
    run()
