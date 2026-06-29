# This script is used to clean the hurricane data

import pandas as pd

# reading data file
hurricane_data = pd.read_csv("./data/raw/hurricanes.csv")

# dropping the null records
hurricane_data = hurricane_data.dropna()

# formatting data: stripping labels from time, latitude, longitude
hurricane_data["Time"] = hurricane_data["Time"].str.rstrip("Z")
hurricane_data["Latitude"] = hurricane_data["Latitude"].str.rstrip("N").astype(float)
hurricane_data["Longitude"] = hurricane_data["Longitude"].str.rstrip("W").astype(float)

# renaming latitude and longitude columns to include units
hurricane_data = hurricane_data.rename(columns={'Latitude': 'Latitude(N)', 'Longitude': 'Longitude(W)'})

# finding and dropping all records where Storm_Names is null or == ---
hurricane_data = hurricane_data.query("Storm_Names != '---'")

# dropping indexing column
hurricane_data = hurricane_data.drop(columns="#")

# saving the cleaned data
# index=False to avoid saving the index column
hurricane_data.to_csv("./data/cleaned/hurricanes.csv", index=False)
