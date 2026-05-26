import requests
import os

def download_mall_customers():
    # Customer segmentation data (standard Kaggle CSV format)
    url = "https://raw.githubusercontent.com/SteffiPouso/Mall-Customers-Dataset/master/Mall_Customers.csv"
    response = requests.get(url)
    if response.status_code == 200:
        with open("mall_customers.csv", "wb") as f:
            f.write(response.content)
        print("Successfully downloaded mall_customers.csv")
    else:
        print(f"Failed to download. Status code: {response.status_code}")

if __name__ == "__main__":
    download_mall_customers()
