# Audit — 2026-12-13 (pre-publication)

- Formulas checked against tests: TVM, EAR, HPR, Sharpe, portfolio, regression, WACC/CAPM, ratios, bond price/duration, Gordon growth, payoffs, put-call parity, FX forward. Tests pass via `python -c "import tests.test_calculators as t; t.test_all()"` (pytest not installed in VM).
- Copyright: no slide/curriculum text reproduced; only topic-area/module names cited. Definitions, examples, checklist prompts and code are original. Disclaimer: not affiliated with or endorsed by CFA Institute, in README and site.
- Secrets/privacy scan: clean (no keys, tokens, passwords, emails, account IDs).
- License: MIT, Eduardo Ramos.
- Accessibility fixes: lang=en, labels wrap inputs, aria-live outputs, button type, focus-visible outline, viewport meta.
- Input validation fixes: non-numeric/NaN/Infinity inputs show a plain error; Python guards for zero volatility, ke<=g, constant x.
- Links: only Google Fonts stylesheet; no broken internal links.
