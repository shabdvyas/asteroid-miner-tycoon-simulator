"""Asteroid Miner Tycoon Simulator

Mine asteroids, upgrade drills and refineries, and grow a space-mining company over simulated seasons.
Stdlib only. Run directly for a seeded autoplay demo.
"""
import math, random
from dataclasses import dataclass, field


@dataclass
class Company:
    cash: float = 5000.0
    stock: float = 0.0
    units: int = 3
    level: int = 1
    reputation: float = 50.0
    history: list = field(default_factory=list)

EVENTS = ['Rich platinum vein found', 'Solar storm slows haulers', 'New buyer raises ore prices', 'Equipment wear needs repairs']
BASE_PRICE = 42

def market_price(day, rng):
    cycle = 1 + 0.25 * math.sin(day / 3.0)
    return round(BASE_PRICE * cycle * rng.uniform(0.85, 1.2), 2)

def produce(c, rng):
    output = c.units * (8 + 4 * c.level) * rng.uniform(0.8, 1.25)
    c.stock += output
    return output

def sell(c, price, fraction=0.8):
    amount = c.stock * fraction
    revenue = amount * price
    c.stock -= amount; c.cash += revenue
    return revenue

def invest(c, rng):
    """Autoplay policy: expand when cash is healthy, upgrade otherwise."""
    if c.cash > 3500 and rng.random() < 0.7:
        c.cash -= 1800; c.units += 1
        return "bought another drill rigs unit"
    if c.cash > 2200:
        c.cash -= 1200; c.level += 1
        return f"upgraded technology to level {c.level}"
    return "saved cash for a safer runway"

def run_day(c, day, rng):
    price = market_price(day, rng)
    made = produce(c, rng)
    event = rng.choice(EVENTS)
    bonus = rng.uniform(-300, 600)
    c.cash += bonus
    c.reputation = max(0, min(100, c.reputation + rng.uniform(-4, 6)))
    revenue = sell(c, price) if price > BASE_PRICE * 0.95 else sell(c, price, 0.35)
    upkeep = c.units * 90 + c.level * 60
    c.cash -= upkeep
    action = invest(c, rng)
    row = (day, price, made, revenue, c.cash)
    c.history.append(row)
    print(f"Day {day:2d} price={price:7.2f} produced={made:5.1f} ore "
          f"revenue={revenue:8.0f} cash={c.cash:9.0f} credits | {event} | {action}")
    return c.cash > 0

def summary(c):
    best = max(c.history, key=lambda r: r[3])
    print("\n=== Final report ===")
    print(f"Cash: {c.cash:,.0f} credits | Stock left: {c.stock:.1f} ore")
    print(f"Units: {c.units} | Tech level: {c.level} | Reputation: {c.reputation:.0f}/100")
    print(f"Best revenue day: day {best[0]} with {best[3]:,.0f} credits")
    worth = c.cash + c.stock * BASE_PRICE + c.units * 1800
    print(f"Estimated company value: {worth:,.0f} credits")
    return worth

def main():
    rng = random.Random(42)
    company = Company()
    print("Asteroid Miner Tycoon Simulator - autoplay demo\n")
    for day in range(1, 21):
        if not run_day(company, day, rng):
            print("Company ran out of cash."); break
    summary(company)


STRATEGY_TIPS = [
    "Watch the trend, not just one round: patterns beat luck.",
    "Keep a reserve for emergencies instead of spending everything.",
    "Upgrade early when you can afford it; small gains compound.",
    "When pressure rises, protect safety before chasing score.",
    "Review the final report and change one decision next run.",
]

def difficulty_curve(rounds=10):
    """Return a simple rising difficulty curve for planning."""
    curve = []
    for r in range(1, rounds + 1):
        curve.append(round(1.0 + 0.18 * r + 0.012 * r * r, 2))
    return curve

def print_strategy_tips():
    print("\nStrategy tips:")
    for i, tip in enumerate(STRATEGY_TIPS, 1):
        print(f"  {i}. {tip}")
    print("Difficulty curve:", difficulty_curve())

if __name__ == "__main__":
    main()
    print_strategy_tips()
