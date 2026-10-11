# This file will track my tasks...

It will also serve as my diary for this project... thinking out loud or whatever. Let's go!
---

## Phase 0: Data Hunt

I need data.
Keeping in mind my end goal: predicting the economic damage
Fields to keep an eye out for: Storm Name, Country, Wind Speed, Category, Population, GDP, Damage$
... I will have to craft my perfect data set from MULTIPLE sources :)

#### Data Set Sources
NOAA - Storm Events Database, Atlantic Hurricane Landfalls (1946-1970 and 1983-2025). 
* Source: https://www.aoml.noaa.gov/hrd/hurdat/International_Hurricanes.html
* Imported into data/raw/hurricanes.csv

Worldometers - Populations of Caribbean Islands. 
* Source: https://www.worldometers.info/world-population/caribbean-population/
* Imported into data/raw/populations.csv

Worldometers - GPD data for Caribbean Islands. 
* Source: https://www.worldometers.info/gdp/gdp-by-country/?source=imf&region=latin-america-and-the-caribbean&year=2024&metric=nominal
* Imported into data/raw/gdp_data.csv

Research Paper - A review of loss and damage in the Caribbean (1994 to 2024)
* Source: https://ca1-clm.edcdn.com/publications/Review-of-loss-and-damage-in-the-Caribbean-1994-2024.pdf?v=1717576292
* Imported into damages.

## Phase 1: Data Inspection

In this phase, I've gone through my hurricanes.csv file, to inspect the data and get familiar with it before writing a script to clean it.

### Done:

- [x] Inspect hurricanes in `notebooks/01_data_inspection.ipynb`
- [x] Clean hurricanes in `src/clean_hurricanes.py` and save `data/cleaned/hurricanes.csv`
- [x] Clean population in `src/clean_population.py` and save `data/cleaned/population.csv`
- [x] Clean damages in `src/clean_damages.py` and save `data/cleaned/damages.csv`
- [x] Inspect and clean GDP in `notebooks/02_data_cleaning.ipynb` and `src/clean_gdp.py`, saved to `data/cleaned/gdp_data.csv`

## Phase 2: Data Cleaning & Preparation

The four source files are cleaned. This phase ends when those files are one master dataset.

### To Do:

- [ ] Write down what is still missing or messy in each cleaned file (pressure stored as `---`, mixed damage currencies, range and minimum reports, GDP rows outside the Caribbean)
- [ ] Make country names match across `hurricanes.csv`, `damages.csv`, `population.csv`, and `gdp_data.csv`
- [ ] Convert population values to numbers
- [ ] Convert every damage amount to USD
- [ ] Adjust those USD amounts for inflation to one common year
- [ ] Pick one damage figure when a report is a range or a minimum, and record the rule used
- [ ] Merge hurricane landfalls with damage, population, and GDP
- [ ] Save the master dataset and note any rows that could not be matched

Deliverable: master dataset ready for analysis.
