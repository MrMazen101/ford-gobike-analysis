# Ford GoBike Trip Analysis

![tests](https://github.com/MrMazen101/ford-gobike-analysis/actions/workflows/tests.yml/badge.svg)

A cleaning script and Streamlit dashboard for 183,416 bike-share trips in the San Francisco Bay Area,
February 2019.

## Findings

- **Trips are short.** The median is 8.6 minutes, and three quarters are under 13.3 minutes.
- **Subscribers dominate.** They made about 89% of the trips.
- **Casual customers ride longer** than subscribers.
- **Age does not explain duration.** The two are not correlated.

| Trips by user type | Trip duration |
|---|---|
| ![Trips by user type](docs/user_type.png) | ![Trip duration](docs/duration_hours.png) |

The full exploration is in the
[course notebook](https://github.com/MrMazen101/DEPI_ML/tree/main/Amit/data-analysis/project).

## Run it

1. Install the packages: `pip install -r requirements.txt`
2. Get the February 2019 Ford GoBike trip data as a CSV file. It needs the `member_birth_year` and
   `member_gender` columns. Save it as `data/fordgobike-tripdataFor201902.csv`.
3. Clean the data: `python data_pipeline.py`
4. Start the dashboard: `streamlit run app.py`

## Cleaning steps

- Remove trips with missing values.
- Work out each rider's age in 2019, the year of the trips.
- Remove ages above 80. Some birth years in the raw data give ages above 100.

## Tests

```bash
pip install pytest
pytest
```

The tests use generated trips, so they do not need the dataset.
