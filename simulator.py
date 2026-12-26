import csv
from pathlib import Path
from datetime import datetime
from config import FEE_RATE, RISK_PER_TRADE, MAX_DAILY_LOSS

LOG = Path("data/trades.csv")
def load_trades():
    if not LOG.exists(): return []
    with LOG.open(newline="", encoding="utf-8") as f: return list(csv.DictReader(f))

def simulate_buy(symbol: str, price: float, equity: float):
    if price <= 0: raise ValueError("Prix invalide")
    risk_budget = equity * RISK_PER_TRADE
    # Démonstration : stop théorique à 2 %; taille limitée par budget de risque.
    stop_distance = price * 0.02
    quantity = risk_budget / stop_distance
    notional = quantity * price
    fee = notional * FEE_RATE
    record = {"date": datetime.now().isoformat(timespec="seconds"), "symbol": symbol,
              "side": "BUY_SIMULATION", "price": round(price, 6),
              "quantity": round(quantity, 8), "notional": round(notional, 2),
              "fee_estimate": round(fee, 2), "status": "SIMULATION ONLY"}
    LOG.parent.mkdir(exist_ok=True)
    exists = LOG.exists()
    with LOG.open("a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=record.keys())
        if not exists: writer.writeheader()
        writer.writerow(record)
    return record
