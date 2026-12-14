"""Original formulas, standard finance math. No curriculum text reproduced."""
import math, statistics

def fv(pv, rate, n): return pv*(1+rate)**n
def pv(fv_, rate, n): return fv_/(1+rate)**n
def annuity_pv(pmt, rate, n): return pmt*(1-(1+rate)**-n)/rate if rate else pmt*n
def ear(nominal, m): return (1+nominal/m)**m-1
def holding_period_return(p0,p1,income=0): return (p1-p0+income)/p0
def sharpe(rp, rf, sd):
    if sd==0: raise ValueError("volatility cannot be zero")
    return (rp-rf)/sd
def portfolio_return(weights, returns): return sum(w*x for w,x in zip(weights,returns))
def portfolio_variance(w1,w2,s1,s2,corr): return w1*w1*s1*s1+w2*w2*s2*s2+2*w1*w2*s1*s2*corr
def regression(xs, ys):
    mx,my=statistics.mean(xs),statistics.mean(ys)
    denom=sum((x-mx)**2 for x in xs)
    if denom==0: raise ValueError("x values must vary")
    slope=sum((x-mx)*(y-my) for x,y in zip(xs,ys))/denom
    return my-slope*mx, slope
def wacc(wd,we,cost_debt,tax,cost_equity): return wd*cost_debt*(1-tax)+we*cost_equity
def capm(rf,beta,market): return rf+beta*(market-rf)
def ratios(revenue,net_income,assets,equity,current_assets,current_liab):
    return {"net_margin":net_income/revenue,"roa":net_income/assets,"roe":net_income/equity,
            "asset_turnover":revenue/assets,"current_ratio":current_assets/current_liab,
            "equity_multiplier":assets/equity}
def bond_price(face,coupon_rate,ytm,n,freq=1):
    c=face*coupon_rate/freq; y=ytm/freq; periods=int(n*freq)
    return sum(c/(1+y)**t for t in range(1,periods+1))+face/(1+y)**periods
def macaulay_duration(face,coupon_rate,ytm,n,freq=1):
    c=face*coupon_rate/freq; y=ytm/freq; periods=int(n*freq); price=bond_price(face,coupon_rate,ytm,n,freq)
    return sum((t/freq)*(c+(face if t==periods else 0))/(1+y)**t for t in range(1,periods+1))/price
def gordon_growth(d1,ke,g):
    if ke<=g: raise ValueError("required return must exceed growth")
    return d1/(ke-g)
def pe_valuation(eps,pe): return eps*pe
def call_payoff(spot,strike,premium=0):
    """Payoff at expiry, max(S-K,0). With a premium it returns the buyer's profit (payoff - premium)."""
    return max(spot-strike,0)-premium
def put_payoff(spot,strike,premium=0):
    """Payoff at expiry, max(K-S,0). With a premium it returns the buyer's profit (payoff - premium)."""
    return max(strike-spot,0)-premium
def put_call_parity_call(put,spot,strike,rate,n): return put+spot-strike/(1+rate)**n
def fx_forward(spot,rate_dom,rate_for,n): return spot*(1+rate_dom)**n/(1+rate_for)**n
ETHICS_CHECKLIST=["Act with integrity","Put clients first","Disclose conflicts of interest","Use reasonable care and diligence","Do not misrepresent","Keep client information confidential","Do not misuse material nonpublic information","Preserve market integrity"]

# --- Expansion: remaining Level I topic areas (original definitions) ---
import random

def z_stat(sample_mean, mu0, sigma, n):
    """How many standard errors the sample mean sits from the claimed mean (known sigma)."""
    if sigma <= 0 or n <= 0: raise ValueError("sigma and n must be positive")
    return (sample_mean - mu0) / (sigma / math.sqrt(n))
def t_stat(sample_mean, mu0, sample_sd, n):
    """Same idea as z, but sigma is estimated from the sample, so use t."""
    if sample_sd <= 0 or n <= 1: raise ValueError("sample_sd positive and n>1 required")
    return (sample_mean - mu0) / (sample_sd / math.sqrt(n))
def z_pvalue_two_sided(z):
    """Chance of a result at least this far from the claim, in either direction."""
    return math.erfc(abs(z) / math.sqrt(2))

def bayes_posterior(prior, likelihood, false_positive):
    """Update a belief after seeing evidence: P(A|B) from P(A), P(B|A), P(B|not A)."""
    for p in (prior, likelihood, false_positive):
        if not 0 <= p <= 1: raise ValueError("probabilities must be in [0,1]")
    denom = prior*likelihood + (1-prior)*false_positive
    if denom == 0: raise ValueError("evidence has zero probability")
    return prior*likelihood / denom
def tree_expected_value(branches):
    """Probability tree: branches are (probability, payoff); probabilities must sum to 1."""
    if abs(sum(p for p, _ in branches) - 1) > 1e-9: raise ValueError("probabilities must sum to 1")
    return sum(p*v for p, v in branches)

def monte_carlo_terminal(s0, mu, sigma, years, n=10000, seed=42):
    """Simulate many possible ending prices (lognormal) instead of one forecast."""
    if s0 <= 0 or sigma < 0 or years <= 0 or n < 100: raise ValueError("bad simulation inputs")
    rng = random.Random(seed); drift = (mu - 0.5*sigma*sigma)*years; vol = sigma*math.sqrt(years)
    ends = sorted(s0*math.exp(drift + vol*rng.gauss(0, 1)) for _ in range(n))
    q = lambda p: ends[min(n-1, int(p*n))]
    return {"mean": sum(ends)/n, "median": q(0.5), "p5": q(0.05), "p95": q(0.95),
            "prob_loss": sum(1 for x in ends if x < s0)/n}

def days_inventory(avg_inventory, cogs): return 365*avg_inventory/cogs
def days_receivables(avg_receivables, revenue): return 365*avg_receivables/revenue
def days_payables(avg_payables, cogs): return 365*avg_payables/cogs
def cash_conversion_cycle(dio, dso, dpo):
    """Days cash is tied up: hold stock + wait to be paid - delay paying suppliers."""
    return dio + dso - dpo

def dupont(revenue, net_income, assets, equity):
    """ROE split into margin x turnover x leverage: where the return comes from."""
    margin, turnover, leverage = net_income/revenue, revenue/assets, assets/equity
    return {"net_margin": margin, "asset_turnover": turnover, "equity_multiplier": leverage,
            "roe": margin*turnover*leverage}
def dupont_five(revenue, ebit, ebt, net_income, assets, equity):
    """Five-factor split adds tax burden and interest burden to the three above."""
    parts = {"tax_burden": net_income/ebt, "interest_burden": ebt/ebit, "ebit_margin": ebit/revenue,
             "asset_turnover": revenue/assets, "equity_multiplier": assets/equity}
    roe = 1.0
    for v in parts.values(): roe *= v
    return {**parts, "roe": roe}

def inventory_cogs(layers, units_sold, method="FIFO"):
    """layers: [(qty, unit_cost)] oldest first. FIFO sells oldest first, LIFO newest first."""
    if method not in ("FIFO", "LIFO"): raise ValueError("method must be FIFO or LIFO")
    total = sum(q for q, _ in layers)
    if units_sold < 0 or units_sold > total: raise ValueError("units_sold out of range")
    ordered = list(layers) if method == "FIFO" else list(reversed(layers))
    remaining, cogs = units_sold, 0.0
    for qty, cost in ordered:
        take = min(qty, remaining); cogs += take*cost; remaining -= take
        if remaining == 0: break
    ending = sum(q*c for q, c in layers) - cogs
    return {"cogs": cogs, "ending_inventory": ending}

def modified_duration(face, coupon_rate, ytm, n, freq=1):
    return macaulay_duration(face, coupon_rate, ytm, n, freq) / (1 + ytm/freq)
def bond_convexity(face, coupon_rate, ytm, n, freq=1):
    """Curvature: duration alone understates gains and overstates losses when yields move a lot."""
    c, y, periods = face*coupon_rate/freq, ytm/freq, int(n*freq)
    price = bond_price(face, coupon_rate, ytm, n, freq)
    return sum((c + (face if t == periods else 0)) * t*(t+1) / (1+y)**(t+2)
               for t in range(1, periods+1)) / (price * freq*freq)
def price_change_approx(mod_dur, convexity, dy):
    """Estimated % price change for a yield move dy (decimal)."""
    return -mod_dur*dy + 0.5*convexity*dy*dy
def bond_ytm(price, face, coupon_rate, n, freq=1):
    """The single yield that makes present value equal the market price (bisection)."""
    if price <= 0: raise ValueError("price must be positive")
    lo, hi = -0.99, 10.0
    for _ in range(200):
        mid = (lo+hi)/2
        if bond_price(face, coupon_rate, mid, n, freq) > price: lo = mid
        else: hi = mid
    return (lo+hi)/2

def equity_multiples(price, eps, sales_per_share, book_per_share, dividend):
    """Price tags relative to fundamentals: earnings, sales, book value, dividend."""
    return {"pe": price/eps, "price_sales": price/sales_per_share,
            "price_book": price/book_per_share, "dividend_yield": dividend/price}
def enterprise_value(market_cap, total_debt, cash):
    """What buying the whole firm costs: equity + debt you assume - cash you get."""
    return market_cap + total_debt - cash
def ev_ebitda(market_cap, total_debt, cash, ebitda):
    return enterprise_value(market_cap, total_debt, cash) / ebitda

def futures_price(spot, rate, years, storage=0.0, convenience_yield=0.0, income_yield=0.0):
    """Cost of carry: futures = spot grown by financing+storage, less benefits of holding."""
    return spot * math.exp((rate + storage - convenience_yield - income_yield) * years)

def swap_fixed_leg_pv(notional, fixed_rate, market_rate, years, freq=1):
    """Present value of the fixed payments in a plain interest-rate swap."""
    periods = int(years*freq); y = market_rate/freq
    return sum(notional*fixed_rate/freq/(1+y)**t for t in range(1, periods+1))
def swap_value_fixed_payer(notional, fixed_rate, market_rate, years, freq=1):
    """Value to the side paying fixed: floating leg (par at reset) minus fixed leg."""
    periods = int(years*freq); y = market_rate/freq
    floating_pv = notional * (1 - 1/(1+y)**periods)
    return floating_pv - swap_fixed_leg_pv(notional, fixed_rate, market_rate, years, freq)
def par_swap_rate(discount_factors, freq=1):
    """Fixed rate that makes the swap worth zero at inception."""
    return (1 - discount_factors[-1]) / (sum(discount_factors)/freq)

def required_return(current, goal, years, inflation=0.0, contributions_pv=0.0):
    """Nominal annual return needed to reach a goal stated in today's money: (1+real)*(1+inflation)-1."""
    if current <= 0 or years <= 0: raise ValueError("current and years must be positive")
    real = ((goal - contributions_pv)/current) ** (1/years) - 1
    return (1+real)*(1+inflation) - 1
def safety_first_ratio(expected_return, threshold, sd):
    """Roy's ratio: excess over the minimum acceptable return per unit of risk."""
    if sd <= 0: raise ValueError("sd must be positive")
    return (expected_return - threshold)/sd
def sortino_ratio(rp, rf, downside_deviation):
    """Like Sharpe, but only harmful (downside) volatility counts as risk."""
    if downside_deviation <= 0: raise ValueError("downside deviation must be positive")
    return (rp - rf)/downside_deviation
def treynor_ratio(rp, rf, beta):
    """Excess return per unit of market (systematic) risk."""
    if beta == 0: raise ValueError("beta cannot be zero")
    return (rp - rf)/beta

def hedge_fund_net_return(gross_return, mgmt_fee=0.02, incentive_fee=0.20, hurdle=0.0):
    """'2 and 20': management fee on assets, incentive fee on profit above the hurdle."""
    after_mgmt = gross_return - mgmt_fee
    incentive = incentive_fee * max(after_mgmt - hurdle, 0)
    return after_mgmt - incentive
def private_capital_multiples(committed, called, distributions, nav):
    """DPI = cash back per unit paid in; TVPI adds remaining value (RVPI)."""
    if called <= 0 or committed <= 0: raise ValueError("called and committed must be positive")
    dpi, rvpi = distributions/called, nav/called
    return {"paid_in_ratio": called/committed, "dpi": dpi, "rvpi": rvpi, "tvpi": dpi+rvpi}
