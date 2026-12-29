# Chipotle (CMG) equity research and valuation

Is Chipotle's share price justified? This project tests it with a DCF, reverse DCF, Monte Carlo simulation and peer multiples.

## Results (price of $37.17 on December 24, 2026)
- Base DCF: $24.30 per share (bear $14.99, bull $37.58)
- Revenue growth implied by the price: about 21% a year for five years
- Monte Carlo (20,000 runs): 80% of outcomes between $19.44 and $30.40

## Files
- `index.html`: interactive dashboard (HTML and JavaScript)
- `cmg_valuation.py`: the valuation model in Python

## Run the model
    pip install numpy
    python cmg_valuation.py

## Limits
Projections are my own assumptions. Peer multiples come from third-party sites on different dates. Not investment advice.
