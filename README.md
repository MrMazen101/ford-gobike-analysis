# Ford GoBike Trip Analysis

![tests](https://github.com/MrMazen101/ford-gobike-analysis/actions/workflows/tests.yml/badge.svg)

A cleaning script and Streamlit dashboard for 183,416 bike-share trips in the San Francisco Bay Area,
February 2019.

![The four sections of the dashboard](docs/demo.gif)

## Findings

- **Trips are short.** The median is 8.6 minutes, and three quarters are under 13.3 minutes.
- **Subscribers dominate.** They made about 89% of the trips.
- **Casual customers ride longer:** a median of 13.0 minutes, against 8.2 for subscribers.
- **Age does not explain duration.** The correlation between them is 0.007.

| Trips by user type | Trip duration |
|---|---|
| ![Trips by user type](docs/user_type.png) | ![Trip duration](docs/duration_hours.png) |

The full exploration is in the
[course notebook](https://github.com/MrMazen101/depi-machine-learning-coursework/tree/main/Amit/data-analysis/project).

## Run it

1. Install the packages: `pip install -r requirements.txt`
2. Start the dashboard: `streamlit run app.py`

The first run downloads the February 2019 trips (7 MB) from the official
[Ford GoBike data](https://s3.amazonaws.com/fordgobike-data/index.html) and cleans them. To do only that step, run
`python data_pipeline.py`.

## Cleaning steps

- Remove trips with missing values.
- Work out each rider's age in 2019, the year of the trips.
- Remove ages above 80. Some birth years in the raw data give ages above 100.

This keeps 174,764 of the 183,416 trips in the copy used for the findings. The current official file has four
fewer trips, and gives the same findings.

## Tests

```bash
pip install pytest
pytest
```

The tests use generated trips, so they do not download the dataset.
