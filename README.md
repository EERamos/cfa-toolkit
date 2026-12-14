# CFA Toolkit, original study calculators

A gift-ready, original toolkit inspired by CFA Level I (2026) topic areas.
**Not affiliated with or endorsed by CFA Institute. No slide or curriculum text is reproduced**, only topic-area names are cited; every definition, example and line of code here is original.
CFA® and Chartered Financial Analyst® are registered trademarks owned by CFA Institute.

Site: https://eeramos.github.io/cfa-toolkit/ (source `docs/index.html`, GitHub Pages from main /docs)

## Calculators
Time value of money · rates & returns · Sharpe · portfolio math · regression ·
WACC & CAPM · FSA ratios · bond price & duration ·
Gordon growth & P/E · option payoff & put-call parity · FX forward · ethics checklist ·
hypothesis test (z/t) · Bayes & probability tree · Monte Carlo simulation ·
working capital (CCC) · DuPont (3- and 5-factor) · inventory FIFO/LIFO ·
bond convexity & YTM · equity multiples & EV/EBITDA · futures pricing (cost of carry) ·
swaps basics · portfolio IPS/risk (required return, safety-first, Sortino, Treynor) ·
alternative investments fees (2-and-20, DPI/RVPI/TVPI). 24 calculators total.

The site shows the core of each card. Five-factor DuPont, EV/EBITDA, put-call parity,
probability-tree expected value, Sortino, Treynor, RVPI, annuity PV, EAR and the par swap
rate are in the Python package (`cfa_toolkit/calculators.py`) only.

## Inventory of source slide set (topic names only, 93 PDFs)
| Topic area | Modules | Module topics |
|---|---:|---|
| Quantitative Methods | 11 | Rates and Returns; Time Value of Money; Statistical Measures; Probability Trees; Portfolio Mathematics; Simulation; Estimation and Inference; Hypothesis Testing; Independence Tests; Simple Linear Regression; Big Data Techniques |
| Economics | 8 | Firms and Market Structures; Business Cycles; Fiscal Policy; Monetary Policy; Geopolitics; International Trade; Capital Flows and FX; Exchange Rate Calculations |
| Corporate Issuers | 7 | Organizational Forms; Stakeholders; Corporate Governance; Working Capital and Liquidity; Capital Investments; Capital Structure; Business Models |
| Financial Statement Analysis | 12 | FSA Introduction; Income Statements; Balance Sheets; Cash Flows I-II; Inventories; Long-Term Assets; Long-Term Liabilities and Equity; Income Taxes; Reporting Quality; Analysis Techniques; Financial Statement Modeling |
| Equity Investments | 8 | Market Organization; Security Market Indexes; Market Efficiency; Equity Securities; Company Analysis; Industry and Competitive Analysis; Forecasting; Equity Valuation |
| Fixed Income | 19 | Instrument Features; Cash Flows; Issuance and Trading; Corporate/Government Markets; Bond Valuation; Yield Measures; Floating-Rate; Term Structure; Interest Rate Risk; Duration; Convexity; Curve Risk; Credit Risk/Analysis; Securitization; ABS; MBS |
| Derivatives | 10 | Instrument/Market Features; Forwards and Contingent Claims; Benefits/Risks/Uses; Arbitrage and Cost of Carry; Forwards; Futures; Swaps; Options; Put-Call Parity; Binomial Model |
| Portfolio Management | 6 | Portfolio Risk and Return I-II; Overview; Planning and Construction; Behavioral Biases; Risk Management |
| Ethics | 5 | Ethics and Trust; Code and Standards; Guidance I-VII; GIPS Introduction; Ethics Application |
| Alternative Investments | 7 | Features/Methods/Structures; Performance; Private Capital; Real Estate and Infrastructure; Natural Resources; Hedge Funds; Digital Assets |

## Run tests
`python -m pytest -q`  (or `python -c "import tests.test_calculators as t; t.test_all()"`)

By Eduardo Ramos, CFA. Education only, not investment advice.
