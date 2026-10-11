# Hurricane-Damage-Prediction-System

## Project Overview

The goal of this project is to build a data-driven system that predicts the economic impact of hurricanes on Caribbean nations and territories.

Rather than predicting whether a hurricane will form, this project focuses on estimating how much damage a storm is likely to cause based on historical hurricane data, geographic information, and socioeconomic factors.

This project serves as a practical application of:

* Python
* Pandas
* NumPy
* Statistical Modeling
* Data Visualization
* Data Engineering
* Monte Carlo Simulation
* MATLAB (maybe)
* LLM integration (explaining model results, not replacing them)

---

## Quick Disclaimer

This project is part data science experiment, part hurricane analytics platform, and part "learn Python by building something cool".

I'm a Computer Science student at University of Houston, Houston Texas (Go Coogs!) from the Caribbean island of St. Lucia, using this project to improve my skills in Python:

* Python
* Pandas
* NumPy
* Data Analysis
* Statistical Modeling
* Software Development

The goal isn't to create a perfect hurricane prediction system overnight. The goal is to learn, build, break things, then fix them (hopefully), and document the journey along the way :)

If you're following this repository, you'll probably see some questionable code, some questionable decisions, and hopefully steady improvement over time. LOL.

Feel free to tag along and watch the project evolve...or don't. Either way, wish me luck.

Okay yap sesh over. It's hurricane season. Let's get to work  XD

---

## Problem Statement

Governments, insurers, businesses, and citizens need to understand the potential impact of approaching storms.

Current hurricane categories alone do not adequately explain expected damages.

This project aims to answer:

> Given a hurricane's characteristics and the location it affects, how much economic damage can be expected?

---

## Project Objectives

### Primary Objective

Predict hurricane-related economic damage using historical data.

### Secondary Objectives

* Analyze historical hurricane trends.
* Identify factors that contribute most to storm damage.
* Compare damage predictions against real-world outcomes.
* Develop a Caribbean vulnerability framework.
* Simulate hypothetical storm scenarios.

---

## Success Criteria

The project will be considered successful if it can:

* Predict historical hurricane damages with reasonable accuracy.
* Improve prediction performance over simple category-based estimates.
* Demonstrate measurable error metrics (MAE, RMSE, R²).
* Successfully generate predictions for active storms during hurricane season.
* Explain a prediction in plain language without changing the model's numbers.

---

# Project Roadmap

## Phase 1: Data Collection

Collect historical hurricane data including:

### Hurricane Information

* Storm Name
* Year
* Category
* Maximum Wind Speed
* Minimum Pressure
* Storm Path Coordinates
* Landfall Locations

### Impact Information

* Economic Damage
* Fatalities
* Homes Destroyed
* Power Outages

### Geographic & Socioeconomic Data

* Population
* GDP
* Population Density
* Elevation
* Coastal Population Percentage

Deliverable:

* Clean and organized datasets.

---

## Phase 2: Data Cleaning & Preparation

Tasks:

* Handle missing values.
* Standardize units.
* Normalize damage estimates.
* Adjust historical damage figures for inflation.
* Merge hurricane and country datasets.

Deliverable:

* Master dataset ready for analysis.

---

## Phase 3: Exploratory Data Analysis

Research Questions:

* Does hurricane category strongly predict damage?
* Does wind speed predict damage better than category?
* Which Caribbean countries are most vulnerable?
* Has hurricane damage increased over time?

Deliverable:

* Visualizations and statistical summaries.

---

## Phase 4: Feature Engineering

Create additional variables such as:

* Distance from storm eye
* Population exposure
* Storm duration
* Storm energy metrics
* Rainfall indicators
* Vulnerability scores

Deliverable:

* Enhanced dataset with predictive features.

---

## Phase 5: Prediction Models

Build and compare:

### Baseline Model

* Category → Damage

### Regression Models

* Multiple Linear Regression

### Advanced Models

* Random Forest
* Gradient Boosting (optional)

Deliverable:

* Working prediction model.

---

## Phase 6: Model Evaluation

Measure performance using:

* Mean Absolute Error (MAE)
* Root Mean Squared Error (RMSE)
* R² Score

Goal:

* Outperform baseline category-only predictions.

Deliverable:

* Model comparison report.

---

## Phase 7: Monte Carlo Simulation

Generate thousands of simulated hurricane scenarios.

Analyze:

* Expected damage
* Best-case outcomes
* Worst-case outcomes
* Risk distributions

Deliverable:

* Risk simulation engine.

---

## Phase 8: Live Hurricane Season Testing

When active storms appear:

1. Gather current storm information.
2. Run prediction model.
3. Record forecasted damages.
4. Compare predictions with actual outcomes.

Deliverable:

* Real-world validation of the system.

---

The phases above produce the numbers. The next phases add an assistant on top of that engine. The assistant explains a result, compares scenarios, and may only report a damage figure that Python already calculated.

## Phase 9: Plain-Language Briefings

Package one model result and send it to the GPT API:

* Storm characteristics used in the prediction
* Estimated damage
* Uncertainty range, once Phase 7 exists
* Country context (population, GDP) and the data sources behind them

The reply is a short briefing a non-specialist can read. Every figure in that briefing is copied from the model output.

Deliverable:

* A function that turns one prediction into a written briefing.

---

## Phase 10: Questions and Scenario Comparisons

Let a user ask follow-up questions about a briefing that was already generated.

Support a small set of comparisons, such as:

* The same island at two storm categories
* The same storm affecting two countries
* A historical storm versus the model's estimate for that storm

Answers stay tied to results the model has already produced. If a comparison has not been run, the assistant says so.

Deliverable:

* A question-and-answer loop over saved predictions.

---

## Phase 11: Approved Calculations

Give the assistant a short list of Python functions it is allowed to call, for example:

* Predict damage for one storm and country
* Compare two scenarios
* Summarize a Monte Carlo distribution

The assistant requests the calculation. The application runs it and returns the numbers. Every loss figure in the reply comes from that function call.

A small FastAPI app, or a local script with the same function list, is enough for this phase.

Deliverable:

* An assistant that calls the prediction engine for every number it reports.

---

## Phase 12: Assistant Checks

Test the numerical model and the assistant separately.

Check that the assistant:

* Refuses to guess when the model has no output
* Does not add causes, dollar amounts, or country facts that were not provided
* Survives a failed or slow API call without presenting a made-up estimate

Record, for each test call:

* API cost
* Response time
* Whether the call failed

Deliverable:

* A checklist and a log showing what the assistant got right, what it refused, and what it cost.

---

# Stretch Goals

* Interactive dashboard (charts, scenarios, and the Phase 9–12 assistant in one place)
* Caribbean Vulnerability Index
* Hurricane risk heat maps
* Climate trend analysis
* Automated NOAA data ingestion
* Real-time prediction updates

---

# Technologies

### Core

* Python
* Pandas
* NumPy

### Visualization

* Matplotlib
* Plotly

### Data Storage

* CSV
* PostgreSQL (maybe)

### Modeling

* Scikit-Learn
* SciPy

### Simulation

* NumPy
* MATLAB

### Assistant

* OpenAI API
* FastAPI (or a small local Python backend with the same function list)

---

# Final Deliverable

A hurricane damage prediction platform capable of:

1. Analyzing historical Caribbean hurricane data.
2. Predicting economic losses from future storms.
3. Simulating hurricane scenarios.
4. Providing real-time predictions during hurricane season.
5. Explaining those predictions in plain language, using an assistant that calls the model for every number.
6. Demonstrating strong Python, statistics, and data science skills.
