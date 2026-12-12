\# AGENTS.md - ContractGuard AI Engineering Rules



\## Architecture \& Design

\- Separate UI presentation (`app.py`) from business/AI logic (`analyzer.py`).

\- Support both PDF uploads (`pypdf`) and raw text input.

\- Include a zero-friction Demo Mode so evaluators can test without an API key.



\## Code Quality \& Testing

\- Enforce input validation (raise ValueError on empty input).

\- Maintain unit tests in `test\_analyzer.py` and verify via `pytest` before every commit.

