import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
import streamlit as st

from data_pipeline import CLEAN_PATH, prepare

BLUE = "#007db8"
LABELS = {
    "user_type": "User type",
    "member_gender": "Gender",
    "bike_share_for_all_trip": "Bike Share for All member",
    "age": "Age (years)",
    "duration_min": "Trip duration (minutes)",
}

st.set_page_config(page_title="Ford GoBike Analysis", page_icon="🚲", layout="wide")
sns.set_theme(style="whitegrid")


@st.cache_data(show_spinner="Getting the trips. The first time downloads 7 MB...")
def load_data():
    if not CLEAN_PATH.is_file():
        prepare()
    return pd.read_csv(CLEAN_PATH)


def show(title, draw, size=(7, 4)):
    st.subheader(title)
    figure, axis = plt.subplots(figsize=size)
    draw(axis)
    figure.tight_layout()
    st.pyplot(figure)
    plt.close(figure)


def count_plot(column):
    def draw(axis):
        sns.countplot(data=trips, x=column, color=BLUE, order=trips[column].value_counts().index, ax=axis)
        axis.set(xlabel=LABELS[column], ylabel="Trips")
    return draw


def histogram(column, bins):
    def draw(axis):
        axis.hist(trips[column], bins=bins, color=BLUE)
        axis.set(xlabel=LABELS[column], ylabel="Trips")
    return draw


def box_plot(category, value, limit=None):
    def draw(axis):
        sns.boxplot(data=trips, x=category, y=value, color=BLUE, showfliers=False, ax=axis)
        axis.set(xlabel=LABELS[category], ylabel=LABELS[value])
        if limit:
            axis.set_ylim(0, limit)
    return draw


try:
    all_trips = load_data()
except OSError as problem:
    st.error(f"The trips could not be downloaded: {problem}")
    st.stop()

st.sidebar.title("🚲 Ford GoBike")
section = st.sidebar.radio("Section", ["Overview", "Single variables", "Comparisons", "Correlation"])
types = sorted(all_trips["user_type"].unique())
selected = st.sidebar.multiselect("User type", types, default=types)
trips = all_trips[all_trips["user_type"].isin(selected)]
if trips.empty:
    st.warning("Select at least one user type.")
    st.stop()

st.title(section)
left, right = st.columns(2)

if section == "Overview":
    cells = st.columns(4)
    cells[0].metric("Trips", f"{len(trips):,}")
    cells[1].metric("Median duration", f"{trips['duration_min'].median():.1f} min")
    cells[2].metric("Median age", f"{trips['age'].median():.0f}")
    cells[3].metric("Subscriber trips", f"{(trips['user_type'] == 'Subscriber').mean():.0%}")
    top = trips["start_station_name"].value_counts().head(10)
    show("Busiest start stations", lambda axis: (axis.barh(top.index[::-1], top.values[::-1], color=BLUE),
                                                 axis.set_xlabel("Trips")), size=(10, 5))
elif section == "Single variables":
    with left:
        show("Trip duration, up to one hour", histogram("duration_min", np.arange(0, 62, 2)))
        show("User type", count_plot("user_type"))
    with right:
        show("Age", histogram("age", 25))
        show("Gender", count_plot("member_gender"))
        show("Bike Share for All", count_plot("bike_share_for_all_trip"))
elif section == "Comparisons":
    with left:
        show("Duration by user type", box_plot("user_type", "duration_min"))
        show("Age by user type", box_plot("user_type", "age"))
    with right:
        show("Duration by gender", box_plot("member_gender", "duration_min"))
        show("Age by gender", box_plot("member_gender", "age"))
    st.caption("Outliers are hidden so the typical trips are readable.")
else:
    correlation = trips["age"].corr(trips["duration_min"])
    st.metric("Correlation between age and trip duration", f"{correlation:.3f}")
    sample = trips.sample(min(5000, len(trips)), random_state=42)
    show("Age and trip duration", lambda axis: (
        axis.scatter(sample["age"], sample["duration_min"], s=8, alpha=0.3, color=BLUE),
        axis.set(xlabel=LABELS["age"], ylabel=LABELS["duration_min"], ylim=(0, 60))), size=(10, 5))
