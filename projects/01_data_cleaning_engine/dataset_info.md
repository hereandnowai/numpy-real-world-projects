# Titanic Dataset Information

This dataset contains information about the passengers onboard the Titanic.

## Columns
| Column | Description | Real-world Context |
|--------|-------------|-------------------|
| PassengerId | Unique ID | Tracking individuals |
| Survived | 0 = No, 1 = Yes | Target outcome for AI modeling |
| Pclass | Ticket class (1, 2, 3) | Socio-economic proxy |
| Name | Name | Nominal data (requires parsing) |
| Sex | Gender | Categorical feature |
| Age | Age in years | Numerical feature (contains missing values) |
| SibSp | # of siblings / spouses aboard | Group membership |
| Parch | # of parents / children aboard | Group membership |
| Ticket | Ticket number | Unique identifier |
| Fare | Passenger fare | Continuous numerical feature |
| Cabin | Cabin number | Location data (mostly missing) |
| Embarked | Port of Embarkation (C, Q, S) | Starting location |

## AI Goal
Clean this raw CSV into a perfect NumPy matrix for predictive modeling.
