# California Housing Dataset

This dataset contains housing data from the 1990 California census.

## Columns
| Column | Description |
|--------|-------------|
| longitude | Longitude of the block |
| latitude | Latitude of the block |
| housing_median_age | Median age of houses in the block |
| total_rooms | Total number of rooms in the block |
| total_bedrooms | Total number of bedrooms (contains NaNs) |
| population | Total population in the block |
| households | Total number of households in the block |
| median_income | Median income of households (in $10,000s) |
| median_house_value | Target: Median house value |
| ocean_proximity | Location relative to the ocean |

## AI Goal
Predict `median_house_value` using multiple linear regression implemented from scratch using NumPy.
