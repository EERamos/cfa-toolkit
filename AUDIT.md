# Audit, 2026-12-13 (pre-publication)

- Formulas checked against tests: TVM, EAR, HPR, Sharpe, portfolio, regression, WACC/CAPM, ratios, bond price/duration, Gordon growth, payoffs, put-call parity, FX forward. Tests pass via `python -c "import tests.test_calculators as t; t.test_all()"` (pytest not installed in VM).
- Copyright: no slide/curriculum text reproduced; only topic-area/module names cited. Definitions, examples, checklist prompts and code are original. Disclaimer: not affiliated with or endorsed by CFA Institute, in README and site.
- Secrets/privacy scan: clean (no keys, tokens, passwords, emails, account IDs).
- License: MIT, Eduardo Ramos.
- Accessibility fixes: lang=en, labels wrap inputs, aria-live outputs, button type, focus-visible outline, viewport meta.
- Input validation fixes: non-numeric/NaN/Infinity inputs show a plain error; Python guards for zero volatility, ke<=g, constant x.
- Links: only Google Fonts stylesheet; no broken internal links.

## Expansion audit, 2026-12-13 (12 new calculators, 24 total)
- Added: hypothesis z/t + p-value, Bayes/tree, Monte Carlo (seeded, deterministic in Python), CCC, DuPont 3/5-factor, FIFO/LIFO, modified duration/convexity/YTM (bisection), equity multiples + EV/EBITDA, futures cost-of-carry, swaps (fixed-leg PV, fixed-payer value, par rate), IPS required return + safety-first/Sortino/Treynor, alt fees (2-and-20 with hurdle) + DPI/RVPI/TVPI.
- Tests: `test_expansion()` added; `test_all()` + `test_expansion()` pass. JS outputs cross-checked in Node against Python (swap 86,589.53; YTM 6.383%, mod. duration 7.51, convexity 71.65, exact match).
- Copyright/secrets: definitions original, topic names only, disclaimer unchanged; no keys/emails/account IDs. Not pushed, local commit only, repo creation pending.

## Audit, 2026-12-14
- All 24 cards recomputed independently (numpy/scipy, closed forms, numerical derivatives for duration and convexity) for the defaults and 2 to 3 other inputs each; the Python module checked the same way, including semiannual bonds and swaps.
- Fixed: swap value at a 0% market rate (was $0); Monte Carlo generator lost precision (float product above 2^53); options card called profit "payoff"; hypothesis test used 1.96 for any n (now t with n - 1 df and a p-value); inventory accepted more units sold than available; clearer messages for ke <= g.
- Stated conventions: annual coupons and Macaulay duration, continuous compounding for futures, FX spot as domestic per 1 foreign, IPS goal in today's money.
- Trademark notice added to README, site footer and package docstring. LICENSE now the full MIT text. Python ethics list matches the site's eight prompts.
