# Scheduled trigger prompt

Paste the block below as the prompt of the scheduled task. It is kept small on purpose:
the run exists to open a 5-hour session window, so it should finish in a few minutes.

---

You are working in the `arcane` repo. Read `CLAUDE.md` first and follow it.

Do ONE small task, then stop:

1. Open `QUEUE.md` and take the first unchecked model.
2. Create `slms/<slug>/` (slug = lowercase model name, `/` → `__`).
3. Write `slms/<slug>/notes.md` from `templates/notes.md`. Fill it from the model's
   Hugging Face card (fetch it once). Mark anything you could not confirm with `(unverified)`.
4. Write `slms/<slug>/infer.py` by copying `templates/infer.py` and setting `MODEL_ID`
   and anything the card requires (chat template, trust_remote_code, dtype).
   Do not download or run the model.
5. Tick the model in `QUEUE.md`, add one line to `LOG.md`
   (`YYYY-MM-DD | <slug> | done` or `| skipped: <reason>`).
6. Commit with message `slm: <slug>` and push to `main`.

If the queue is empty, add one line to `LOG.md` saying so, commit, push, and stop.
