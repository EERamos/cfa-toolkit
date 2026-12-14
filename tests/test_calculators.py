import math, sys; sys.path.insert(0,".")
from cfa_toolkit.calculators import *
def close(a,b): assert math.isclose(a,b,rel_tol=1e-9,abs_tol=1e-9), (a,b)
def test_all():
    close(fv(100,0.1,2),121); close(pv(121,0.1,2),100); close(ear(0.12,12),0.12682503013196977)
    close(holding_period_return(100,110,5),0.15); close(sharpe(0.12,0.02,0.2),0.5)
    close(portfolio_return([.6,.4],[.1,.05]),0.08); close(math.sqrt(portfolio_variance(.5,.5,.2,.1,0)),math.sqrt(.0125))
    a,b=regression([1,2,3],[2,4,6]); close(a,0); close(b,2)
    close(wacc(.4,.6,.05,.25,.12),0.087); close(capm(.02,1.2,.10),0.116)
    x=ratios(1000,100,2000,800,300,150); close(x["roe"],0.125); close(x["current_ratio"],2)
    close(bond_price(1000,.05,.05,10),1000); assert 7 < macaulay_duration(1000,.05,.05,10) < 9
    close(gordon_growth(2,.10,.03),28.571428571428573); close(pe_valuation(5,15),75)
    close(call_payoff(120,100,5),15); close(put_payoff(80,100,5),15)
    close(put_call_parity_call(5,100,100,.05,1),9.761904761904763)
    close(fx_forward(20,.10,.05,1),20.952380952380953); assert len(ETHICS_CHECKLIST)==8

def test_expansion():
    close(z_stat(52,50,10,100),2.0); close(t_stat(52,50,10,100),2.0)
    close(z_pvalue_two_sided(1.96),0.04999579029644086)
    close(bayes_posterior(0.01,0.99,0.05),1/6); close(tree_expected_value([(0.6,100),(0.4,-50)]),40)
    mc=monte_carlo_terminal(100,0.08,0.20,1,n=20000,seed=42)
    assert 104 < mc["mean"] < 112 and mc["p5"] < mc["median"] < mc["p95"] and 0.25 < mc["prob_loss"] < 0.45
    assert mc==monte_carlo_terminal(100,0.08,0.20,1,n=20000,seed=42)
    close(days_inventory(600,3650),60); close(cash_conversion_cycle(60,45,30),75)
    d=dupont(1000,100,2000,800); close(d["roe"],0.125); close(d["equity_multiplier"],2.5)
    close(dupont_five(1000,200,160,100,2000,800)["roe"],0.125)
    f=inventory_cogs([(10,5),(10,7)],10,"FIFO"); l=inventory_cogs([(10,5),(10,7)],10,"LIFO")
    close(f["cogs"],50); close(f["ending_inventory"],70); close(l["cogs"],70); close(l["ending_inventory"],50)
    md=modified_duration(1000,.05,.05,10); cx=bond_convexity(1000,.05,.05,10)
    assert 7 < md < 8 and cx > 0
    approx=price_change_approx(md,cx,0.01); actual=bond_price(1000,.05,.06,10)/1000-1
    assert abs(approx-actual) < 0.002, (approx,actual)
    close(bond_ytm(1000,1000,.05,10),0.05)
    y=bond_ytm(900,1000,.05,10); assert y > 0.05; close(bond_price(1000,.05,y,10),900)
    m=equity_multiples(50,2.5,10,25,1); close(m["pe"],20); close(m["dividend_yield"],0.02)
    close(enterprise_value(1000,300,100),1200); close(ev_ebitda(1000,300,100,150),8)
    close(futures_price(100,.05,1),105.12710963760242)
    close(futures_price(100,.05,1,storage=.01,convenience_yield=.02,income_yield=.01),103.0454533953517)
    close(swap_value_fixed_payer(1_000_000,.04,.04,5),0)
    assert swap_value_fixed_payer(1_000_000,.03,.05,5) > 0
    close(par_swap_rate([.98,.96,.94]),0.06/2.88)
    close(required_return(100,121,2),0.10); close(required_return(100,121,2,inflation=.02),0.122)
    close(safety_first_ratio(.10,.02,.16),0.5); close(sortino_ratio(.12,.02,.10),1.0)
    close(treynor_ratio(.12,.02,1.25),0.08)
    close(hedge_fund_net_return(.20),0.144); close(hedge_fund_net_return(.01),-0.01)
    close(hedge_fund_net_return(.20,hurdle=.05),0.154)
    pc=private_capital_multiples(100,80,40,60); close(pc["tvpi"],1.25); close(pc["dpi"],0.5)
