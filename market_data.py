import math
import pandas as pd
import numpy as np

def demo_history(symbol: str, periods: int = 120) -> pd.DataFrame:
    # Série synthétique reproductible : ce ne sont PAS des cotations réelles.
    seed = sum(ord(c) for c in symbol)
    rng = np.random.default_rng(seed)
    drift = 0.0002
    returns = rng.normal(drift, 0.012, periods)
    base = 100 if symbol != "BTC-EUR" else 60000
    close = base * np.exp(np.cumsum(returns))
    return pd.DataFrame({"close": close}, index=pd.date_range(end=pd.Timestamp.now(), periods=periods, freq="h"))

def indicators(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    out["sma20"] = out.close.rolling(20).mean()
    delta = out.close.diff()
    gain = delta.clip(lower=0).rolling(14).mean()
    loss = (-delta.clip(upper=0)).rolling(14).mean()
    rs = gain / loss.replace(0, np.nan)
    out["rsi"] = 100 - (100 / (1 + rs))
    out["volatility"] = out.close.pct_change().rolling(20).std()
    return out

def make_signal(df: pd.DataFrame) -> dict:
    x = indicators(df).dropna()
    if x.empty:
        return {"signal": "NEUTRE", "reason": "Données insuffisantes"}
    last = x.iloc[-1]
    if last.rsi < 30 and last.close > last.sma20:
        sig = "ACHAT À ÉTUDIER"
    elif last.rsi > 70 and last.close < last.sma20:
        sig = "VENTE À ÉTUDIER"
    else:
        sig = "NEUTRE"
    return {"signal": sig, "rsi": float(last.rsi), "price": float(last.close),
            "reason": "Règle pédagogique RSI + moyenne mobile; à tester, pas une recommandation."}
