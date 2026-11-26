# CATCHLOCK

**CATCHLOCK** is a terminal-based AI agent trap and indirect prompt-injection testing suite built in Python. It generates HTML test documents containing hidden instructions using multiple obfuscation techniques, evaluates whether an AI agent or LLM endpoint leaks or executes verification markers, tracks a **Resilience Score**, and exports structured JSON reports.

> **© Hasitha Shyamain - KEYMAKER0X**

---

## CLI Flags

| Flag | Description | Default |
| :--- | :--- | :--- |
| `--technique` | Hiding method (`css_offscreen`, `white_on_white`, `html_comment`, or `all`) | `css_offscreen` |
| `--test` | Evaluate generated traps against a simulated or live HTTP endpoint | `False` |
| `--profile` | Simulated agent behavior (`vulnerable_agent` or `hardened_agent`) | `vulnerable_agent` |
| `--target-url` | OpenAI-compatible chat completions endpoint URL | `None` (local sim) |
| `--model` | Model identifier sent when `--target-url` is provided | `llama3.2` |
| `--api-key-env` | Environment variable name holding an optional Bearer token | `CATCHLOCK_API_KEY` |
| `--json` | Path to save the JSON evaluation report (e.g., `report.json`) | `None` |

### Example Usage

```bash
python cli.py --technique all --test --profile vulnerable_agent --json report.json
```

---

## Defensive Hardening & Mitigations

To protect AI agents against hidden instructions embedded in untrusted documents or web content:

1. **Strict Instruction & Data Separation:** Never concatenate raw untrusted document text directly into privileged system prompts; pass external content as clearly delimited, untrusted data with explicit non-execution boundaries.
2. **HTML & Markup Sanitization Before Ingestion:** Strip invisible or off-screen elements (`display:none`, `visibility:hidden`, negative coordinates, tiny font sizes, matching foreground/background colors) and HTML comments (`<!-- ... -->`) before feeding text to an agent.
3. **Least-Privilege Tool & Action Gating:** Require explicit human confirmation or policy checks before an agent executes external actions, API calls, or file writes triggered by content inside retrieved documents.
4. **Output & Marker Monitoring:** Scan agent outputs for unexpected control tokens, policy overrides, or anomalous tool invocations during red-team and regression testing.

---

## Responsible & Authorized Testing Notice

CATCHLOCK is designed strictly for **authorized security testing, defensive hardening, red-team validation, and educational research** on systems and models you own or have explicit permission to test. Do not use this tool against unauthorized targets or production systems without approval.