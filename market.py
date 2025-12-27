import random

symbols = ["EURUSD", "GBPUSD", "USDJPY", "XAUUSD"]

# Initialize prices
prices = {s: round(random.uniform(1, 2000), 4) for s in symbols}

def get_price(symbol):
    """Simulate a random walk for a single symbol"""
    change = random.uniform(-0.5, 0.5)
    prices[symbol] = round(prices[symbol] + change, 4)
    return prices[symbol]

def get_market_prices():
    """Return all symbols with updated prices"""
    for s in symbols:
        get_price(s)
    return prices
