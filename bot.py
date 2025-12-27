import threading
import time
import random
from market import get_price

STRATEGIES = ["Random", "Momentum", "MeanReversion"]

bot_running = {}
TRADE_LOG_FILE = "trade_logs.txt"

def log_trade(user, symbol, hit_type, balance):
    now = time.localtime()
    date_str = time.strftime("%Y-%m-%d", now)
    time_str = time.strftime("%H:%M:%S", now)
    with open(TRADE_LOG_FILE, "a") as f:
        f.write(f"{date_str}, {time_str}, {symbol}, {hit_type}, {balance}\n")

def start_bot(user, symbol, strategy):
    bot_running[user["username"]] = True

    entry_price = get_price(symbol)
    target = round(entry_price + random.uniform(0.5, 2.0), 4)
    stoploss = round(entry_price - random.uniform(0.5, 2.0), 4)

    def run_bot():
        while bot_running[user["username"]]:
            price = get_price(symbol)

            if price >= target:
                user["balance"] += (target - entry_price) * 100  # example pnl
                log_trade(user, symbol, "TARGET", user["balance"])
                bot_running[user["username"]] = False
                break
            elif price <= stoploss:
                user["balance"] -= (entry_price - stoploss) * 100  # example pnl
                log_trade(user, symbol, "STOPLOSS", user["balance"])
                bot_running[user["username"]] = False
                break

            time.sleep(1)

    threading.Thread(target=run_bot).start()
    return target, stoploss

def stop_bot(user):
    bot_running[user["username"]] = False

def get_trade_logs():
    try:
        with open(TRADE_LOG_FILE, "r") as f:
            return f.read().splitlines()
    except FileNotFoundError:
        return []
    


def clear_trade_logs():
    open(TRADE_LOG_FILE, "w").close()

