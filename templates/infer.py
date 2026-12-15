"""Minimal CPU inference test for one small language model.

Usage:  python infer.py "your prompt"   (pip install torch transformers)
"""
import sys
import time

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

MODEL_ID = "org/model"  # set per model
MAX_NEW_TOKENS = 128
TRUST_REMOTE_CODE = False

prompt = sys.argv[1] if len(sys.argv) > 1 else "Explain what a small language model is in two sentences."

tok = AutoTokenizer.from_pretrained(MODEL_ID, trust_remote_code=TRUST_REMOTE_CODE)
model = AutoModelForCausalLM.from_pretrained(
    MODEL_ID, torch_dtype=torch.float32, trust_remote_code=TRUST_REMOTE_CODE
)
model.eval()

if tok.chat_template:
    ids = tok.apply_chat_template(
        [{"role": "user", "content": prompt}], add_generation_prompt=True, return_tensors="pt"
    )
else:
    ids = tok(prompt, return_tensors="pt").input_ids

start = time.perf_counter()
with torch.no_grad():
    out = model.generate(ids, max_new_tokens=MAX_NEW_TOKENS, do_sample=False)
elapsed = time.perf_counter() - start

new = out[0, ids.shape[1]:]
print(tok.decode(new, skip_special_tokens=True))
print(f"\n--- {len(new)} tokens in {elapsed:.1f}s ({len(new) / elapsed:.1f} tok/s)")
