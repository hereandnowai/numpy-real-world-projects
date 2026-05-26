import requests
import os
import gzip
import numpy as np

def download_mnist():
    base_url = "https://storage.googleapis.com/cvdf-datasets/mnist/"
    files = [
        "train-images-idx3-ubyte.gz",
        "train-labels-idx1-ubyte.gz",
        "t10k-images-idx3-ubyte.gz",
        "t10k-labels-idx1-ubyte.gz"
    ]
    
    os.makedirs("mnist_data", exist_ok=True)
    
    for f in files:
        if not os.path.exists(os.path.join("mnist_data", f)):
            print(f"Downloading {f}...")
            r = requests.get(base_url + f)
            with open(os.path.join("mnist_data", f), "wb") as file:
                file.write(r.content)
        else:
            print(f"{f} already exists.")

if __name__ == "__main__":
    download_mnist()
