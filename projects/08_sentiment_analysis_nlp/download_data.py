import requests
import tarfile
import io
import os

def download_imdb():
    url = "https://ai.stanford.edu/~amaas/data/sentiment/aclImdb_v1.tar.gz"
    if not os.path.exists('aclImdb'):
        print("Downloading ACL IMDB dataset (this may take a minute)...")
        response = requests.get(url)
        with tarfile.open(fileobj=io.BytesIO(response.content), mode="r:gz") as tar:
            tar.extractall()
        print("Extraction complete.")
    else:
        print("Dataset already exists.")

if __name__ == "__main__":
    download_imdb()
