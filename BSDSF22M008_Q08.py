

from multiprocessing import Process, Manager
import random
import time

def fetch_stock_price(shared_dict, stock_symbol):
    print(f"Fetching price for {stock_symbol}...")
   
    time.sleep(random.uniform(0.5, 1.5))
    price = round(random.uniform(100, 500), 2)
    shared_dict[stock_symbol] = price
    print(f"{stock_symbol} price stored: {price}")

if __name__ == "__main__":
   
    with Manager() as manager:
        stock_cache = manager.dict()
      
        stocks = ["AAPL", "GOOGL", "AMZN", "TSLA", "MSFT"]

        processes = []
        for symbol in stocks:
            p = Process(target=fetch_stock_price, args=(stock_cache, symbol))
            p.start()
            processes.append(p)

        for p in processes:
            p.join()

        print("\nFinal Shared Stock Cache:")
        for symbol, price in stock_cache.items():
            print(f"{symbol}: ${price}")
