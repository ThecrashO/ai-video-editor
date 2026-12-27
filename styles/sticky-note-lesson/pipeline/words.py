"""Print when every word is spoken, in source seconds, on this computer (nothing is uploaded).

Uses a sherpa-onnx omnilingual CTC model, which reads Burmese mixed with English. Download one (about 0.8 GB) from
https://github.com/k2-fsa/sherpa-onnx/releases/tag/asr-models :
  sherpa-onnx-omnilingual-asr-1600-languages-1B-ctc-int8-2025-11-12.tar.bz2
Usage:  python pipeline/words.py video.mp4 path/to/model-folder [start end]
The spelling is rough: use it for times, and check every caption with the speaker.
"""
import glob
import subprocess
import sys

import numpy as np


def main(video, folder, a=0.0, b=None):
    import sherpa_onnx
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-vn", "-af", "highpass=f=80,loudnorm=I=-18", "-ac", "1",
                          "-ar", "16000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, "<i2").astype(np.float32) / 32768
    rec = sherpa_onnx.OfflineRecognizer.from_omnilingual_asr_ctc(
        model=glob.glob(folder + "/*.onnx")[0], tokens=folder + "/tokens.txt", num_threads=2)
    h = 160
    e = np.convolve(np.sqrt((x[:len(x) // h * h].reshape(-1, h) ** 2).mean(1)), np.ones(15) / 15, "same")
    i, end = int(a * 100), min(len(e), int(b * 100) if b else len(e))
    while i < end:  # 7-12 s pieces, split at the quietest point
        j = end if end - i <= 1200 else i + 700 + int(np.argmin(e[i + 700:i + 1200]))
        s = rec.create_stream()
        s.accept_waveform(16000, x[i * h:j * h])
        rec.decode_stream(s)
        word, t0 = "", None
        for k, t in [*zip(s.result.tokens, s.result.timestamps), (" ", 0)]:
            if not k.strip():
                if word:
                    print(f"{i / 100 + t0:8.2f}  {word}")
                word, t0 = "", None
            else:
                t0 = t if t0 is None else t0
                word += k
        i = j


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], *map(float, sys.argv[3:5]))
