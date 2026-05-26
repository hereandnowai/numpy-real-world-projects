import requests
import os

def download_housing():
    # California Housing dataset (standard format compatible with np.genfromtxt)
    url = "https://raw.githubusercontent.com/ageron/handson-ml2/master/datasets/housing/housing.csv"
    response = requests.get(url)
    if response.status_code == 200:
        with open("housing.csv", "wb") as f:
            f.write(response.content)
        print("Successfully downloaded housing.csv")
    else:
        print(f"Failed to download. Status code: {response.status_code}")

if __name__ == "__main__":
    download_housing()
