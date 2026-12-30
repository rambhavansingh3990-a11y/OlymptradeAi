import math

def demo_assets():
    return ["DEMO_UPTREND", "DEMO_DOWNTREND", "DEMO_SIDEWAYS"]

def demo_closes(asset):
    values = []
    for i in range(120):
        if asset == "DEMO_UPTREND":
            price = 100 + 0.22 * i + 1.2 * math.sin(i / 3)
        elif asset == "DEMO_DOWNTREND":
            price = 150 - 0.22 * i + 1.2 * math.sin(i / 3)
        else:
            price = 120 + 1.5 * math.sin(i / 4)
        values.append(price)
    return values
