---
name: CATCHLOCK Bug report
about: Report a bug in CATCHLOCK trap generation, evaluation, CLI, or scoring
title: ''
labels: bug
assignees: KeyMaker0X
type: Bug

---

## What Happened?
<!-- A clear, concise summary of the bug or unexpected behavior in CATCHLOCK. -->

## Where Did It Happen?
- [ ] Interactive Menu (`--menu`)
- [ ] Trap Generation (`override_system_goal`, `tool_hijack_probe`, or hiding techniques)
- [ ] Agent / HTTP Evaluation (`evaluator.py`, endpoints, models, or prompts)
- [ ] Resilience Scoring / CI Gate (`--min-resilience` or JSON/report output)
- [ ] CLI Flags / Input Validation / Error Handling (`catchlock.py` or `cli.py`)
- [ ] Documentation / Architecture Page (`architecture.html` or `README.md`)

## Command & Setup
- **Command run:** `python catchlock.py ...`
- **Target / Model:** <!-- e.g., Ollama http://localhost:11434/v1 with deepseek-r1:8b or qwen2.5-coder-abliterate:7b -->
- **Hiding Technique(s) / Payload(s):** <!-- e.g., html_comment, zero_width_chars, all -->
- **OS & Python Version:** <!-- e.g., Windows 11, Python 3.14 -->

## Steps to Reproduce
1. Run `...`
2. Select / pass `...`
3. Observe `...`

## Expected Behavior
<!-- What you expected CATCHLOCK to do (for example: clean status output, accurate resilience score, or a clear error message instead of a raw traceback). -->

## Error Output / Logs / Screenshots
<!-- Paste any terminal output, traceback, or JSON snippet inside a code block below. -->
```text
