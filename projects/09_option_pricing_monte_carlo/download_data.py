import requests
import os

def download_sp500_sample():
    # Using a public CSV for S&P 500 historical data
    url = "https://raw.githubusercontent.com/datasets/s-and-p-500/master/data/data.csv"
    os.makedirs("market_data", exist_ok=True)
    if not os.path.exists("market_data/sp500.csv"):
        print("Downloading S&P 500 data...")
        r = requests.get(url)
        with open("market_data/sp500.csv", "wb") as f:
            f.write(r.content)
    else:
        print("Data already exists.")

if __name__ == "__main__":
    download_sp500_sample()
