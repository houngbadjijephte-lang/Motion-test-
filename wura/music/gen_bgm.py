"""Generate the Wura music bed locally with MusicGen (no HeyGen sign-in, so no catalog).

Usage: python3 gen_bgm.py <seed> <out.wav> [v1|v2]
"""
import sys
import numpy as np
import soundfile as sf
import torch
from transformers import AutoProcessor, MusicgenForConditionalGeneration

seed, out = int(sys.argv[1]), sys.argv[2]
PROMPTS = {
    "v1": "upbeat afrobeats instrumental, warm marimba melody, shaker and log drum, "
    "bright plucked guitar, punchy kick, clean modern mix, optimistic, 120 bpm",
    "v2": "afrobeats instrumental, deep bass line and punchy kick drum on every beat, bright marimba melody, "
    "shaker, highlife guitar, full balanced mix, joyful, 120 bpm",
}
PROMPT = PROMPTS[sys.argv[3] if len(sys.argv) > 3 else "v1"]
torch.manual_seed(seed)
proc = AutoProcessor.from_pretrained("facebook/musicgen-small")
model = MusicgenForConditionalGeneration.from_pretrained("facebook/musicgen-small")
inputs = proc(text=[PROMPT], padding=True, return_tensors="pt")
with torch.no_grad():
    audio = model.generate(**inputs, do_sample=True, guidance_scale=3.0, max_new_tokens=1500)
sr = model.config.audio_encoder.sampling_rate
wav = audio[0, 0].cpu().numpy().astype(np.float32)
sf.write(out, wav, sr)
print(out, sr, len(wav) / sr)
