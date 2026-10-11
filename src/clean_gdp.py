# This script is used to clean the gdp data

import pandas as pd
import re

# reading data file
gdp_data = pd.read_csv("./data/raw/gdp_data.csv")

# dropping the null records
gdp_data = gdp_data.dropna()

# dropping the # column
gdp_data = gdp_data.drop(columns="#")

# standardize country names
gdp_data["Country"] = gdp_data["Country"].str.replace(r"\bSt\b\.?\s*", "Saint ", regex=True, case=False)
gdp_data["Country"] = gdp_data["Country"].str.replace(r"\s*&\s*", " and ", regex=True)

# creating regex patterns to match the short GDP label
BREAKDOWN_PATTERNS = [
    {
        "name": "pattern_1",
        "regex": r"\$(\d+(?:\.\d+)?)\s*(million|billion|trillion)\s*\ufffd?\(\s*(\w+)\s*,\s*(\d{4})\)\s*$",
    },
    {
        "name": "pattern_2",
        "regex": r"\$(\d+(?:\.\d+)?)\s*(million|billion|trillion)\s*\ufffd?\(\s*(\w+)\s*\)\s*$",
    },
    {
        "name": "pattern_3",
        "regex": r"\$(\d+(?:\.\d+)?)\s*(million|billion|trillion)\s*$",
    },
]

# creating parse status column
gdp_data["parse_status"] = "unprocessed"
for col in ["GDP Amount", "GDP Unit", "GDP Source", "GDP Source Year"]:
    gdp_data[col] = pd.NA

# creating breakdown column
BREAKDOWN_COL = "GDP"

# go through each row, keep the first pattern that fits
for index, row in gdp_data.iterrows():
    text = row[BREAKDOWN_COL]

    for pattern in BREAKDOWN_PATTERNS:
        match = re.match(pattern["regex"], text)
        if not match:
            continue

        # every match has an amount and a unit, those are group 1 and group 2
        gdp_data.loc[index, "parse_status"] = pattern["name"]
        gdp_data.loc[index, "GDP Amount"] = match.group(1)
        gdp_data.loc[index, "GDP Unit"] = match.group(2)

        # pattern_1 groups: amount, unit, source, year
        # pattern_2 groups: amount, unit, source; year stays empty
        # pattern_3 groups: amount, unit; source and year stay empty
        if pattern["name"] == "pattern_1":
            gdp_data.loc[index, "GDP Source"] = match.group(3)
            gdp_data.loc[index, "GDP Source Year"] = match.group(4)
        elif pattern["name"] == "pattern_2":
            gdp_data.loc[index, "GDP Source"] = match.group(3)

        # a row that already matched must not be parsed again
        break

# format the rest of the table

# function to convert text to numbers and strip unwanted characters
def to_number(values):
    text = values.astype(str).str.strip()
    negative = text.str.startswith("?")
    text = text.str.replace(r"[$,%\s?]", "", regex=True)
    numbers = pd.to_numeric(text)
    return numbers.mask(negative, -numbers)

# convert the three columns to numbers
for col in ["GDP (Full Value)", "GDP Growth", "GDP per Capita"]:
    gdp_data[col] = to_number(gdp_data[col])

# drop unnecessary columns
cleaned_gdp = gdp_data.drop(columns=["GDP", "parse_status"])
# rearrange columns based on preference, adding %+$ and % units
cleaned_gdp = cleaned_gdp[["Country", "GDP Amount", "GDP Unit", "GDP Source", "GDP Source Year", "GDP (Full Value)", "GDP Growth", "GDP per Capita"]]
cleaned_gdp = cleaned_gdp.rename(columns={
    "GDP (Full Value)": "GDP Full Value ($)",
    "GDP Growth": "GDP Growth (%)",
    "GDP per Capita": "GDP per Capita ($)",
})

# save the cleaned file
cleaned_gdp.to_csv("./data/cleaned/gdp_data.csv", index=False)

