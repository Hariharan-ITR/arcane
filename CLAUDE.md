# arcane: rules for scheduled runs

Purpose: small, cheap SLM tasks fired on a schedule so a Claude session window starts early.
The output is useful too: one folder per small language model with a fact sheet and a
ready-to-run CPU inference script.

## Rules
- One task per run: the top unchecked model in `QUEUE.md`, or, if the queue is empty, a short
  research pass on new SLMs that refills the queue. Small edits only. Never refactor other folders.
- Keep `notes.md` under 40 lines. Facts come from the Hugging Face model card; anything
  else is marked `(unverified)`. No invented benchmark numbers.
- `infer.py` stays a thin copy of `templates/infer.py`: CPU-first, transformers only,
  no extra dependencies. Do not download or run models during a scheduled run.
- Do not edit `templates/`, `PROMPT.md` or this file unless the owner asks.
- Commits: plain message `slm: <slug>` or `research: <date>`, no trailer. Push straight to `main`.
- If anything blocks (model gated, card missing, push fails), log it in `LOG.md` and stop.

## Layout
- `QUEUE.md` — models to cover, top first. The owner adds lines here.
- `LOG.md` — one line per run.
- `templates/` — `notes.md` and `infer.py` starting points.
- `slms/<slug>/` — `notes.md` + `infer.py` per model.
- `research/<date>.md` — new-SLM scans, written when the queue is empty.
