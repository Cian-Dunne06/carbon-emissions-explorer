# Carbon Emissions Explorer

A website and data analysis project that draws attention to the scale of the global CO₂ crisis. It stems from a personal interest in renewable energy and protecting our planet.

Built for my Leaving Certificate Computer Science coursework project (2025).

## Features

- **Data cleaning (pandas):** filters a public dataset to 2019, removes incomplete rows and ranks 190 countries by CO₂ emissions
- **Analysis and charts (Pygal):** bar and pie charts of the top 10 emitters and all countries, plus mean and median emissions
- **Website (HTML/CSS/JavaScript):** Home, Carbon Emissions, Recommendations and a feedback form with client-side validation

## Tech

Python · pandas · Pygal · HTML · CSS · JavaScript

## Project structure

```
Artefact/   The website, Python scripts, dataset and generated charts
Report/     The original project report (investigation, design, build log, evaluation)
```

## Running it

To view the website, open `Artefact/Home.html` in a browser. No setup is needed.

To regenerate the data and charts:

```bash
pip install -r requirements.txt
cd Artefact
python clean_data.py      # creates data.csv and top10.csv
python analyse_data.py    # creates the SVG charts and prints the mean and median
```

## Data
[Carbon (CO2) Emissions](https://www.kaggle.com/datasets/ravindrasinghrana/carbon-co2-emissions) by ravindrasinghrana on Kaggle (CC0: Public Domain).

## Changes since submission

The original submitted version is preserved in the commit history and documented in `Report/`. In December 2026 I revisited the code:

- Replaced row-count deletion with filtering on the `Date` column. The original counts were off by one and left a single 2018 row (Guyana) in the 2019 data.
- Fixed the top 10 export, which relied on a side effect of `drop(inplace=True)`, by using `head(10)`
- Renamed variables and scripts for clarity, improved chart titles and formatted the printed statistics
- Added `requirements.txt` and `.gitignore`

## What I'd do differently
With what I now know about web development and JavaScript, I'd build a better user experience with more interactive features. I'd also go deeper into the analysis and draw more conclusions: for example, comparing countries per person using the per-capita column the dataset already includes (which I removed at the time), and looking at what lower-emission countries do differently.
