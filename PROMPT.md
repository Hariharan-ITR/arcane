# Scheduled trigger prompt

Paste the block below as the prompt of the cloud scheduled task.

---

You are running a scheduled task in the `arcane` repo. Read `CLAUDE.md` first and follow it.
Do ONE small task, then stop.

**Find your task:** open `QUEUE.md` and take the first unchecked item (`- [ ]`).

**If there is a task:**
1. Create `slms/<slug>/` (slug = lowercase model id, `/` → `__`).
2. Write `slms/<slug>/notes.md` from `templates/notes.md`, filled from the model's
   Hugging Face card. Mark anything you could not confirm with `(unverified)`.
3. Write `slms/<slug>/infer.py` by copying `templates/infer.py`; set `MODEL_ID` and anything
   the card requires. Do not download or run the model.
4. Tick the item in `QUEUE.md`.

**If there is no unchecked task:** research the latest small language models (under ~4B params)
released or updated in the last 60 days. Use the web and Hugging Face.
1. Write `research/<YYYY-MM-DD>.md`: up to 5 models, one short entry each (model id, maker,
   params, release date, why it is notable, source link). No guessed numbers.
2. Append the models that are not already in `QUEUE.md` or `slms/` to `QUEUE.md` as `- [ ] <hf id>`,
   so the next runs pick them up.

**Always finish with:** one line in `LOG.md` (`YYYY-MM-DD | <slug or research> | done` or
`| skipped: <reason>`), then commit (`slm: <slug>` or `research: <date>`) and push to `main`.
