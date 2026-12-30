from dataclasses import dataclass
from typing import Sequence

@dataclass(frozen=True)
class Signal:
    signal: str
    reason: str
    ema_fast: float | None = None
    ema_slow: float | None = None
    rsi: float | None = None

def ema(values: Sequence[float], period: int) -> float:
    if period < 1 or len(values) < period:
        raise ValueError("Not enough values for EMA")
    alpha = 2.0 / (period + 1)
    current = sum(values[:period]) / period
    for value in values[period:]:
        current = alpha * value + (1 - alpha) * current
    return current

def rsi(values: Sequence[float], period: int = 14) -> float:
    if len(values) < period + 1:
        raise ValueError("Not enough values for RSI")
    changes = [values[i] - values[i - 1] for i in range(1, len(values))]
    recent = changes[-period:]
    gains = sum(max(x, 0.0) for x in recent) / period
    losses = sum(max(-x, 0.0) for x in recent) / period
    if losses == 0:
        return 100.0 if gains else 50.0
    rs = gains / losses
    return 100.0 - (100.0 / (1.0 + rs))

def generate_signal(closes: Sequence[float]) -> Signal:
    prices = [float(x) for x in closes]
    if any(x <= 0 for x in prices):
        raise ValueError("Close prices must be positive")
    if len(prices) < 50:
        return Signal("WAIT", f"Need at least 50 closed candles; received {len(prices)}")
    fast, slow, momentum = ema(prices, 9), ema(prices, 21), rsi(prices, 14)
    if fast > slow and momentum >= 55:
        return Signal("BUY", "EMA 9 above EMA 21; RSI confirms upward momentum", fast, slow, momentum)
    if fast < slow and momentum <= 45:
        return Signal("SELL", "EMA 9 below EMA 21; RSI confirms downward momentum", fast, slow, momentum)
    return Signal("WAIT", "Trend and RSI confirmation do not agree", fast, slow, momentum)
