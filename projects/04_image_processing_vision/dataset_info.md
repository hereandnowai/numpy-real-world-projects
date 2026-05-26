# Image Processing Dataset Info

For this project, we utilize a real JPEG image (Mona Lisa) to demonstrate how images are stored as NumPy arrays.

## Data Structure
- An image is a 3D NumPy array: (Height, Width, Channels).
- Channels: 0=Red, 1=Green, 2=Blue (RGB).
- Values: 0 to 255 (uint8).

## AI Goal
Transform the image using convolutions (Sobel filters, Gaussian blur) implemented purely via NumPy slicing and dot products.
