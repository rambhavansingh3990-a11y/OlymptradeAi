from kivy.app import App
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button

def ema(values, period):
    alpha = 2.0 / (period + 1)
    value = sum(values[:period]) / period
    for price in values[period:]:
        value = alpha * price + (1 - alpha) * value
    return value

def rsi(values, period=14):
    changes = [values[i] - values[i-1] for i in range(1, len(values))]
    recent = changes[-period:]
    gains = sum(max(x, 0) for x in recent) / period
    losses = sum(max(-x, 0) for x in recent) / period
    if losses == 0:
        return 100.0 if gains else 50.0
    rs = gains / losses
    return 100 - 100 / (1 + rs)

def sample_prices(kind):
    import math
    out = []
    for i in range(120):
        if kind == "UPTREND":
            p = 100 + .22*i + 1.2*math.sin(i/3)
        elif kind == "DOWNTREND":
            p = 150 - .22*i + 1.2*math.sin(i/3)
        else:
            p = 120 + 1.5*math.sin(i/4)
        out.append(p)
    return out

def signal(prices):
    fast, slow, momentum = ema(prices, 9), ema(prices, 21), rsi(prices)
    if fast > slow and momentum >= 55:
        return "BUY", "EMA 9 > EMA 21; RSI confirms momentum"
    if fast < slow and momentum <= 45:
        return "SELL", "EMA 9 < EMA 21; RSI confirms momentum"
    return "WAIT", "Trend and RSI confirmation do not agree"

class SignalApp(App):
    def build(self):
        root = BoxLayout(orientation="vertical", padding=dp(22), spacing=dp(14))
        root.add_widget(Label(text="[b]OLYMPTRADE AI[/b]", markup=True, font_size="25sp", size_hint_y=None, height=dp(54)))
        root.add_widget(Label(text="EMA 9/21 + RSI 14 | Educational demo", font_size="14sp", size_hint_y=None, height=dp(30)))
        self.output = Label(text="Tap a button to generate a sample signal.", font_size="17sp", halign="center", valign="middle")
        self.output.bind(size=lambda *_: setattr(self.output, "text_size", self.output.size))
        root.add_widget(self.output)
        for kind in ("UPTREND", "DOWNTREND", "SIDEWAYS"):
            button = Button(text=f"Test {kind}", size_hint_y=None, height=dp(52))
            button.bind(on_release=lambda _, k=kind: self.show_signal(k))
            root.add_widget(button)
        root.add_widget(Label(text="DEMO ONLY — uses generated prices. No live market feed and no trade execution. Signals are not financial advice.", font_size="12sp"))
        return root

    def show_signal(self, kind):
        result, reason = signal(sample_prices(kind))
        self.output.text = f"{kind}\n\n{result}\n{reason}\n\nSample data only"

if __name__ == "__main__":
    SignalApp().run()
