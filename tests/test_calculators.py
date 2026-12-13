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
    close(fx_forward(20,.10,.05,1),20.952380952380953); assert len(ETHICS_CHECKLIST)==7
