"""CMG valuation: DCF, reverse DCF and Monte Carlo. $ in millions except per share.
Run: pip install numpy ; python cmg_valuation.py"""
import numpy as np

PRICE, SHARES, CASH = 37.17, 1267.7, 1000      # close 12/24/26; Q3'26 diluted shares and cash
BASE_REV, BASE_MARGIN = 12930, 0.153           # 2026E (analyst's own estimate)
TAX, DA, CAPEX = 0.25, 0.031, 0.058

def dcf(g=0.105, m5=0.17, wacc=0.095, tg=0.035):
    """5-year unlevered FCF plus Gordon growth terminal value, per share."""
    rev, pv = BASE_REV, 0
    for t in range(1, 6):
        rev = rev * (1 + g)
        margin = BASE_MARGIN + (m5 - BASE_MARGIN) * t / 5
        fcf = rev * (margin * (1 - TAX) + DA - CAPEX)
        pv = pv + fcf / (1 + wacc) ** t
    tv = fcf * (1 + tg) / (wacc - tg)
    return (pv + tv / (1 + wacc) ** 5 + CASH) / SHARES

def implied_growth(price=PRICE):
    """Reverse DCF: the revenue growth needed to justify the market price."""
    lo, hi = 0.0, 0.4
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if dcf(g=mid) < price else (lo, mid)
    return mid

def monte_carlo(n=20000, seed=7):
    r = np.random.default_rng(seed)
    return dcf(r.normal(.105, .02, n), r.normal(.17, .015, n),
               r.normal(.095, .006, n), r.uniform(.0275, .0425, n))

if __name__ == "__main__":
    sims = monte_carlo()
    print(f"Base DCF ${dcf():.2f} | bear ${dcf(.07,.15,.105,.03):.2f} | bull ${dcf(.14,.19,.09,.04):.2f}")
    print(f"Implied growth {implied_growth():.1%}")
    print("MC p10/p50/p90:", np.percentile(sims, [10,50,90]).round(2), f"P(>price) {(sims>PRICE).mean():.1%}")
