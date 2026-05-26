import requests
import os

def download_breast_cancer():
    # Breast Cancer Wisconsin (Diagnostic) Dataset from UCI/Kaggle
    url = "https://raw.githubusercontent.com/jbrownlee/Datasets/master/breast-cancer-wisconsin.data.csv"
    response = requests.get(url)
    if response.status_code == 200:
        with open("breast_cancer.csv", "wb") as f:
            f.write(response.content)
        print("Successfully downloaded breast_cancer.csv")
    else:
        print(f"Failed to download. Status code: {response.status_code}")

if __name__ == "__main__":
    download_breast_cancer()
