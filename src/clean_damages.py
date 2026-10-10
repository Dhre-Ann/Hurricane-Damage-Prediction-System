# This script is used to clean the damages data

import pandas as pd
import re

# reading data file
damages_data = pd.read_csv("./data/raw/damages.csv")

# dropping the null records
damages_data = damages_data.dropna()

# ______________________________________________________________________________________________________________
# Formatting Data

# splitting the "Breakdown of loss and damage costs" column at the \r\n character
damages_data["Breakdown of loss and damage costs"] = (damages_data["Breakdown of loss and damage costs"].str.split("\r\n"))

# creating a new row for each item in list
damages_data = damages_data.explode("Breakdown of loss and damage costs")

# stripping whitespace from the breakdown column
damages_data["Breakdown of loss and damage costs"] = damages_data["Breakdown of loss and damage costs"].str.strip()

# resetting index
damages_data = damages_data.reset_index(drop=True)

# saving the exploded data for further processing
damages_data.to_csv("./data/interim/damages_exploded.csv", index=False)

# ______________________________________________________________________________________________________________


# assigning a new column for the parse status
BREAKDOWN_COL = "Breakdown of loss and damage costs"

# defaulting values to unprocessed and NA
damages_data["parse_status"] = "unprocessed"
for col in ["Year", "Storm Name", "Amount", "Amount Low", "Amount High", "Currency", "Amount Type"]:
    damages_data[col] = pd.NA 

'''
Specifying Breakdown Patterns
Order matters: The first pattern that matches a row wins, then the loop stops
pattern_4 MUST be first (to handle ranges), then 2, then 1 and 3
'''
BREAKDOWN_PATTERNS = [
    {
        "name": "pattern_4",
        "regex": r"(\d{4})\s+(.*?)\s+\$([\d,]+)\s+to\s+\$([\d,]+)\s*([A-Z]{3})\s*$",
        "amount_type": "range",
    },
    {
        "name": "pattern_2",
        "regex": r"(\d{4})\s+(.*?)\s+>\$([\d,]+)\s*([A-Z]{3})\s*$",
        "amount_type": "minimum",
    },
    {
        "name": "pattern_1",
        "regex": r"(\d{4})\s+(.*?)\s+\$([\d,]+)\s*([A-Z]{3})\s*$",
        "amount_type": "exact",
    },
    {
        "name": "pattern_3",
        "regex": r"(\d{4})\s+(.*?)\s+(?<!\$)([\d,]+)\s*([A-Z]{3})\s*$",
        "amount_type": "exact",
    },
]

# go through exploded rows and keep the first pattern that fits.
for index, row in damages_data.iterrows():
    # Grab the raw breakdown text for this row.
    text = row[BREAKDOWN_COL]
    
    # go through each pattern and check if it fits
    for pattern in BREAKDOWN_PATTERNS:
        match = re.match(pattern["regex"], text)
        if not match:
            continue
        
        # if it fits, assign the values to the corresponding columns
        damages_data.loc[index, "parse_status"] = pattern["name"]
        damages_data.loc[index, "Year"] = match.group(1)
        damages_data.loc[index, "Storm Name"] = match.group(2)
        damages_data.loc[index, "Amount Type"] = pattern["amount_type"]


        if pattern["amount_type"] == "range":
            damages_data.loc[index, "Amount Low"] = match.group(3)
            damages_data.loc[index, "Amount High"] = match.group(4)
            damages_data.loc[index, "Currency"] = match.group(5)
            # Amount stays null; copying either end into it would hide the fact that this is a range
        else:
            amount = match.group(3)
            damages_data.loc[index, "Amount"] = amount
            damages_data.loc[index, "Amount Low"] = amount
            damages_data.loc[index, "Currency"] = match.group(4)

            # An exact report has a known ceiling: it is the same number
            # A minimum report (>$...) has no ceiling, so Amount High stays null
            if pattern["amount_type"] == "exact":
                damages_data.loc[index, "Amount High"] = amount

        # Stop trying later patterns; a row that already matched must not be parsed again
        break

# dropping the raw breakdown column
cleaned_damages = damages_data.drop(columns=[BREAKDOWN_COL, "parse_status"])

# saving the cleaned data
cleaned_damages.to_csv("./data/cleaned/damages.csv", index=False)