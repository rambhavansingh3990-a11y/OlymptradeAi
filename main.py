import argparse
import os
import time
from datetime import datetime

from dotenv import load_dotenv
from olympbot.engine import generate_signal
from olympbot.demo import demo_assets, demo_closes
from olympbot.adapter import LiveAdapterNotConfigured

load_dotenv()

def print_signal(asset, closes):
    result = generate_signal(closes)
    now = datetime.now().astimezone().strftime("%Y-%m-%d %H:%M:%S %Z")
    print(f"[{now}] {asset:<20} {result.signal:<5} | {result.reason}", flush=True)

def run_demo():
    print("DEMO ONLY — generated sample prices, not live market data.")
    for asset in demo_assets():
        print_signal(asset, demo_closes(asset))

def run_live():
    if os.getenv("LIVE_DATA_VERIFIED", "false").lower() != "true":
        raise SystemExit("SAFE STOP: Live API candle retrieval is not verified. Read README.md.")
    token = os.getenv("OLYMPTRADE_ACCESS_TOKEN", "").strip()
    if not token:
        raise SystemExit("SAFE STOP: Add your own authorized token to the local .env file.")
    adapter = LiveAdapterNotConfigured(token)
    delay = max(15, int(os.getenv("POLL_SECONDS", "60")))
    count = max(50, int(os.getenv("CANDLE_COUNT", "100")))
    print("Signal-only live loop started. Ctrl+C to stop.")
    while True:
        try:
            for asset in adapter.fetch_all_assets():
                closes = adapter.fetch_closed_candle_closes(asset, count=count)
                print_signal(asset, closes)
            time.sleep(delay)
        except KeyboardInterrupt:
            print("\nStopped.")
            break
        except Exception as exc:
            print(f"Adapter error: {type(exc).__name__}: {exc}", flush=True)
            time.sleep(delay)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--demo", action="store_true")
    args = parser.parse_args()
    run_demo() if args.demo else run_live()
