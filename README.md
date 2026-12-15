# arcane

Small scheduled triggers for optimal Claude session setup. Each run does one tiny SLM task
(a fact sheet + a CPU inference script for one model) so a session window opens early.

- `PROMPT.md` — the prompt the scheduled task runs
- `CLAUDE.md` — rules the run follows
- `QUEUE.md` — models to cover next
- `LOG.md` — one line per run
- `templates/` — starting files
- `slms/<slug>/` — results, one folder per model
- `research/` — new-SLM scans when the queue runs dry
