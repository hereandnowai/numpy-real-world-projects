import requests
import os

def download_titanic():
    url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
    response = requests.get(url)
    if response.status_code == 200:
        with open("titanic.csv", "wb") as f:
            f.write(response.content)
        print("Successfully downloaded titanic.csv")
    else:
        print(f"Failed to download. Status code: {response.status_code}")

if __name__ == "__main__":
    download_titanic()
