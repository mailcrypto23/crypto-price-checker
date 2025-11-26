# Simple Crypto Price Checker (Binance)
# Fetches BTC/USDT price from Binance public API and prints it every N seconds.
import requests
import time
import argparse
import sys

BINANCE_ENDPOINT = "https://api.binance.com/api/v3/ticker/price?symbol=BTCUSDT"

def get_btc_price():
    try:
        response = requests.get(BINANCE_ENDPOINT, timeout=10)
        response.raise_for_status()
        data = response.json()
        return float(data["price"])
    except Exception as e:
        print("Error fetching price:", e, file=sys.stderr)
        return None

def run_loop(interval):
    print("🔄 BTC Price Checker (Binance API) — interval:", interval, "seconds\n")
    try:
        while True:
            price = get_btc_price()
            if price is not None:
                print(f"💰 BTC Price: ${price:,.2f}")
            else:
                print("⚠️ Failed to retrieve price.")
            time.sleep(interval)
    except KeyboardInterrupt:
        print("\nStopped by user. Goodbye!")

def main():
    parser = argparse.ArgumentParser(description='Simple BTC/USDT price checker using Binance public API.')
    parser.add_argument('-i', '--interval', type=float, default=5.0, help='Polling interval in seconds (default: 5)')
    args = parser.parse_args()
    if args.interval < 0.1:
        print("Interval too small. Use >= 0.1s", file=sys.stderr)
        return
    run_loop(args.interval)

if __name__ == '__main__':
    main()
