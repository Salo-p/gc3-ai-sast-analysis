# GC3 AI SAST Vulnerability Analysis & Triage

Quantitative evaluation of the UK Government Cyber Coordination Centre (GC3) AI SAST one-shot prompt (`one-shot-minimum-sast-prompt.md`) across three Python modules covering database management, machine learning forecasting, and a Flask web application.

## Methodology
1. **Static Analysis:** Applied the UK Gov `uk-gov-cyber/GC3-AI-SAST-Toolkit` one-shot prompt across `db_manager.py`, `investments.py`, and `app.py` using source-to-sink validation and negative-control gates.
2. **Evidence Triage:** Classified all 12 candidate observations into GC3 lifecycle states (`promoted`, `hardening_item`, and `disconfirmed`) mapped to CWE categories.
3. **Data Wrangling & Metrics:** Built `analyse_sast.py` using `pandas` to quantify signal-to-noise rates, severity distributions, and module-level risk concentration.

## Key Findings & Metrics
- **Modules Audited:** 3 Python files (`app.py`, `db_manager.py`, `investments.py`)
- **Total Items Triaged:** 12 (3 Promoted, 6 Hardening Items, 3 Disconfirmed)
- **Actionable Signal Rate:** 75.0% | **Disconfirmed Rate:** 25.0%
- **Notable Promoted Findings Identified for Remediation:**
  - `CWE-22` (Critical): Unsanitized multipart upload filename passed to `os.path.join()` and `os.remove()` in Flask `/analyse`.
  - `CWE-489` / `CWE-209` (High): Hardcoded `debug=True` in Flask entrypoint and raw exception reflection in HTTP 500 responses.
  - `CWE-798` / `CWE-256` (High): Hardcoded default user account and plaintext password schema in SQLite initialization.

## Next Steps
- Remediate promoted findings using `uuid` server-generated filenames, `Argon2id` password hashing, and environment-gated debug settings.
- Expand evaluation to compare the GC3 staged prompt pack against the one-shot baseline.
