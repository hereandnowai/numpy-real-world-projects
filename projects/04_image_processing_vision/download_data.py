import requests
import os

def download_sample_image():
    # A public domain image from Wikipedia/Wikimedia
    url = "https://upload.wikimedia.org/wikipedia/commons/thumb/e/ec/Mona_Lisa%2C_by_Leonardo_da_Vinci%2C_from_C2RMF_retouched.jpg/687px-Mona_Lisa%2C_by_Leonardo_da_Vinci%2C_from_C2RMF_retouched.jpg"
    response = requests.get(url)
    if response.status_code == 200:
        with open("sample_image.jpg", "wb") as f:
            f.write(response.content)
        print("Successfully downloaded sample_image.jpg")
    else:
        print(f"Failed to download. Status code: {response.status_code}")

if __name__ == "__main__":
    download_sample_image()
