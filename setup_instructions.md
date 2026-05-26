# Setup Instructions

## 1. Environment Setup
We recommend using a clean virtual environment to avoid conflicts.

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## 2. Using Jupyter
Each project includes a Jupyter Notebook. To start the notebook server:

```bash
jupyter notebook
```

## 3. Downloading Datasets
Each project folder contains a `download_data.py` script. Before running the notebook, navigate to the project folder and run:

```bash
python download_data.py
```

## 4. Why ONLY NumPy?
By removing Pandas and Scikit-Learn, you are forced to understand the underlying mathematics of AI:
- How memory is laid out in arrays.
- Vectorized operations instead of loops.
- Matrix transformations and gradients.
- Direct manipulation of raw data buffers.
