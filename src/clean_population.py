# This script is used to clean the population data

import pandas as pd

population_data = pd.read_csv("./data/raw/population.csv")

# no null values found, renaming column
population_data = population_data.rename(columns={'Population 2026': 'Population'})

# saving the cleaned data
population_data.to_csv("./data/cleaned/population.csv", index = False)