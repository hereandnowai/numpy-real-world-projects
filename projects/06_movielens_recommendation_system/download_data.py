import requests
import zipfile
import io
import os

def download_movielens_small():
    url = "https://files.grouplens.org/datasets/movielens/ml-latest-small.zip"
    response = requests.get(url)
    if response.status_code == 200:
        z = zipfile.ZipFile(io.BytesIO(response.content))
        z.extractall(".")
        print("Successfully downloaded and extracted ml-latest-small")
        # Rename or note the directory: ml-latest-small
    else:
        print(f"Failed to download. Status code: {response.status_code}")

if __name__ == "__main__":
    download_movielens_small()
