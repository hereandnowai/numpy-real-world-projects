# NumPy to AI Engineer: Instructor Guide

This guide provides an overview of the curriculum and how to teach each project.

## Curriculum Philosophy
The "NumPy-First" approach ensures that students understand the **mathematical mechanics** before relying on black-box libraries like Scikit-Learn or PyTorch.

## Project Breakdown & Key Concepts

### 1-3: The Foundations
- **01: Data Cleaning**: Focus on `np.nan`, `np.where`, and data type management.
- **02: Linear Regression**: Matrix multiplication (`@`) and the `(X^T X)^{-1} X^T y` Normal Equation.
- **03: Logistic Regression**: The Sigmoid function and Gradient Descent optimization.

### 4-6: Advanced Mathematical Models
- **04: Image Processing**: Convolutions using sliding windows/indexing and kernel math.
- **05: K-Means Clustering**: Euclidean distance calculation and iterative centroid updates.
- **06: Recommendation Systems**: Singular Value Decomposition (SVD) and latent features.

### 7-10: Cutting-Edge AI
- **07: Neural Networks**: The Chain Rule (Backpropagation) implemented via matrix calculus.
- **08: NLP Sentiment**: Log-probabilities and Naive Bayes vectorization.
- **09: Monte Carlo**: Stochastic simulations and Geometric Brownian Motion (GBM).
- **10: Reinforcement Learning**: Markov Decision Processes and the Bellman Equation (Q-Learning).

## Teaching Tips
1. **Always Visualize**: Encourage students to use `matplotlib` (the only allowed non-NumPy helper) to plot losses, price paths, or clusters.
2. **Dimension Matching**: Most errors will be `ValueError: shapes not aligned`. Teach students to use `.shape` after every operation.
3. **Broadcasting**: Explain how NumPy handles operations between different sized arrays.
