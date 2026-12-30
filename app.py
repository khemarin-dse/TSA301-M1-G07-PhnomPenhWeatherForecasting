"""Simple weather forecast page for Phnom Penh (TSA301 Group 07).

Run from the project folder:  streamlit run app.py
The Forecast tab reads results/forecasts.csv, so it matches the report.
The other tabs run all six models from notebooks/project/forecast_models.py.
"""
import sys
from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st

ROOT = Path(__file__).parent
FORECAST_FILE = ROOT / "results" / "forecasts.csv"
sys.path.insert(0, str(ROOT / "notebooks" / "project"))
from forecast_models import MODELS, TARGETS, fit_models, forecasts  # noqa: E402

# name -> (short idea, explanation, strength, weakness)
INFO = {
    "Naive": (
        "Tomorrow will be like the last day we saw.",
        "It copies the most recent observed value to every future day.",
        "Very simple, and works well when the weather changes slowly.",
        "Always gives a flat line, so it cannot see any change coming.",
    ),
    "Seasonal Naive": (
        "This day will be like the same date last year.",
        "For each future date, it copies the value from one year earlier.",
        "Follows the time of year.",
        "One unusual day last year is copied straight into the forecast.",
    ),
    "SES": (
        "An average that trusts recent days more.",
        "SES means Simple Exponential Smoothing. Newer days get more weight and older days fade away.",
        "Smooths out random ups and downs, which helps with rain.",
        "Gives a flat line. For temperature it puts all the weight on the last day, so it equals Naive.",
    ),
    "Seasonal Smoothing": (
        "The recent level plus the usual pattern of the season.",
        "It keeps track of the current level and what is normal for each day of the year, and updates both.",
        "Can follow the season.",
        "More complex, and daily weather is noisy.",
    ),
    "ARIMA": (
        "Learns how one day is linked to the day before.",
        "For temperature it looks at day-to-day changes. For rain it looks at the amounts themselves.",
        "Uses the link between neighbouring days.",
        "That link gets weak when looking 8 to 14 days ahead.",
    ),
    "SARIMA": (
        "ARIMA that also looks at last year.",
        "It starts from the same date last year and adjusts it using how this year differs from last year.",
        "Uses both recent days and the yearly season.",
        "Last year's unusual days can still affect the result.",
    ),
}
UNITS = {"temperature_mean": "°C", "rainfall": "mm"}
NAMES = {"temperature_mean": "Temperature", "rainfall": "Rain"}

st.set_page_config(page_title="Phnom Penh Weather Forecast", page_icon="🌦️")


def load_forecast():
    data = pd.read_csv(FORECAST_FILE, parse_dates=["date", "issue_date", "origin"])
    temp = data[data["target"] == "temperature_mean"].set_index("date").sort_index()
    rain = data[data["target"] == "rainfall"].set_index("date").sort_index()
    return temp, rain


def load_weather(name):
    data = pd.read_csv(ROOT / "data" / "raw" / name, skiprows=3, parse_dates=["time"])
    data = data.rename(columns={"temperature_2m_mean (°C)": "temperature_mean", "rain_sum (mm)": "rainfall"})
    return data.set_index("time")[TARGETS]


@st.cache_data(show_spinner="Running all 6 models...")
def run_all_models():
    """Same data and steps as notebook 06, but keeping every model."""
    official = pd.read_csv(FORECAST_FILE, parse_dates=["date", "origin"])
    keys = official[official["target"] == TARGETS[0]][["origin", "date", "lead"]].reset_index(drop=True)
    origin = keys["origin"].iloc[0]
    old = load_weather("Phnom_Penh_Weather_2015_2026.csv").loc[:"2026-12-08"]
    new = load_weather("Phnom_Penh_Weather_Operational.csv").loc["2026-12-09":origin]
    history = pd.concat([old, new])
    train = pd.read_csv(ROOT / "data" / "processed" / "train.csv", index_col="date", parse_dates=True)
    past = pd.read_csv(ROOT / "results" / "cp3_validation_predictions.csv")

    rows = []
    for target in TARGETS:
        result = forecasts(history[target], keys, fit_models(train[target], target))
        errors = past[past["target"] == target]
        for model in MODELS:
            error = errors["actual"] - errors[model]
            by_lead = error.groupby(errors["lead"])
            part = result[["date", "lead"]].copy()
            part["forecast"] = result[model]
            part["lower_80"] = part["forecast"] + part["lead"].map(by_lead.quantile(0.10))
            part["upper_80"] = part["forecast"] + part["lead"].map(by_lead.quantile(0.90))
            if target == "rainfall":
                part[["lower_80", "upper_80"]] = part[["lower_80", "upper_80"]].clip(lower=0)
            part["target"], part["model"] = target, model
            rows.append(part)
    return pd.concat(rows, ignore_index=True)


@st.cache_data
def load_scores():
    return pd.read_csv(ROOT / "results" / "model_comparison.csv")


def describe_rain(expected, highest):
    """Turn millimetres into plain words and advice."""
    if expected < 1:
        icon, words = "🌤️", "Little or no rain expected"
    elif expected < 10:
        icon, words = "🌦️", "Some light rain expected"
    else:
        icon, words = "🌧️", "A lot of rain expected"

    if expected >= 1:
        advice = "☂️ Take an umbrella."
    elif highest >= 1:
        advice = "☂️ Rain is still possible, so a small umbrella is a good idea."
    else:
        advice = "😎 You probably don't need an umbrella."
    return icon, words, advice


def chart(data, title, unit, color):
    """Dots for expected values, bars for the likely range."""
    table = data.reset_index()
    table["Day"] = table["date"].dt.strftime("%a %d %b")
    base = alt.Chart(table).encode(x=alt.X("Day:N", sort=None, title=None, axis=alt.Axis(labelAngle=-45)))
    tips = [
        alt.Tooltip("Day:N"),
        alt.Tooltip("forecast:Q", title=f"Expected ({unit})", format=".1f"),
        alt.Tooltip("lower_80:Q", title=f"Low ({unit})", format=".1f"),
        alt.Tooltip("upper_80:Q", title=f"High ({unit})", format=".1f"),
    ]
    scale = alt.Scale(zero=False) if unit == "°C" else alt.Scale(zero=True)
    likely = base.mark_bar(opacity=0.25, color=color, size=30).encode(
        y=alt.Y("lower_80:Q", title=unit, scale=scale), y2="upper_80:Q", tooltip=tips
    )
    expected = base.mark_point(filled=True, size=90, color=color).encode(y="forecast:Q", tooltip=tips)
    st.subheader(title)
    st.altair_chart(likely + expected, width="stretch")
    st.caption("Dot = expected value. Shaded bar = the likely range.")


st.title("🌦️ Phnom Penh Weather Forecast")
st.write("See the expected temperature and rain, and compare the 6 forecasting models.")

if not FORECAST_FILE.exists():
    st.error("Forecast file not found. Put app.py in the main project folder, next to the results folder.")
    st.stop()

temp, rain = load_forecast()
dates = list(temp.index)
today = pd.Timestamp.now(tz="Asia/Bangkok").normalize().tz_localize(None)

forecast_tab, models_tab, compare_tab = st.tabs(["🌦️ Forecast", "📚 The 6 models", "⚖️ Compare models"])

with forecast_tab:
    st.success(
        "⭐ **Recommended forecast.** Temperature uses the **Naive** model and rain uses **SES**. "
        "They had the smallest average error on 2024-2025 data (temperature: Naive tied with SES, "
        "and Naive is simpler)."
    )
    if today > dates[-1]:
        st.warning(f"These forecasts ended on {dates[-1]:%d %B %Y}. They are old and do not describe today's weather.")

    day = st.selectbox(
        "Choose a day",
        dates,
        index=dates.index(today) if today in dates else 0,
        format_func=lambda d: f"{d:%A, %d %B %Y}" + (" (today)" if d == today else ""),
    )

    t, r = temp.loc[day], rain.loc[day]
    icon, words, advice = describe_rain(r["forecast"], r["upper_80"])

    st.header(f"{icon} {words}")

    left, right = st.columns(2)
    with left:
        st.metric("🌡️ Average temperature", f"{t['forecast']:.1f} °C")
        st.write(f"Likely between **{t['lower_80']:.1f}** and **{t['upper_80']:.1f} °C**")
        st.caption("Average over the whole day and night, not the hottest time.")
    with right:
        st.metric("💧 Rain", f"{r['forecast']:.1f} mm")
        st.write(f"Likely between **{r['lower_80']:.1f}** and **{r['upper_80']:.1f} mm**")
        st.caption("Total rain for the day.")

    st.info(advice)

    st.divider()
    st.header("All 7 days")
    temp_tab, rain_tab, table_tab = st.tabs(["Temperature", "Rain", "Table"])
    with temp_tab:
        chart(temp, "Average temperature", "°C", "#e4572e")
    with rain_tab:
        chart(rain, "Rain", "mm", "#2e86de")
    with table_tab:
        table = pd.DataFrame(
            {
                "Day": [f"{d:%a %d %b}" for d in dates],
                "Temperature (°C)": temp["forecast"].map("{:.1f}".format).values,
                "Rain (mm)": rain["forecast"].map("{:.1f}".format).values,
            }
        )
        st.dataframe(table, hide_index=True, width="stretch")

    with st.expander("How should I read this?"):
        st.markdown(
            f"""
- **Likely range:** the real value should fall inside it about 8 times out of 10.
- **Why are the days so similar?** The models carry the latest weather level forward,
  so they cannot predict sudden changes or storms.
- **Data used:** weather up to {temp['origin'].iloc[0]:%d %B %Y}. Forecast made on {temp['issue_date'].iloc[0]:%d %B %Y}.
- This is a student project. For warnings, check the official weather service.
    """
        )

all_models = run_all_models()
scores = load_scores()

with models_tab:
    st.write("A **model** is a method for guessing future weather from past weather. Choose one to learn about it.")
    model = st.selectbox("Choose a model", MODELS)
    idea, how, good, weak = INFO[model]
    st.subheader(f"{model}: {idea}")
    st.write(how)
    st.markdown(f"✅ **Good:** {good}\n\n⚠️ **Weak:** {weak}")

    for target, color in zip(TARGETS, ["#e4572e", "#2e86de"]):
        unit = UNITS[target]
        picked = all_models[(all_models["model"] == model) & (all_models["target"] == target)].set_index("date")
        score = scores[(scores["model"] == model) & (scores["target"] == target)].iloc[0]
        chosen = bool(score["selected_on_validation"])
        chart(picked, f"{NAMES[target]} forecast by {model}", unit, color)
        note = "✅ This model is used in the Forecast tab." if chosen else "Shown for learning only, not the official forecast."
        st.write(f"Average past error: **{score['validation_MAE']:.2f} {unit}**. {note}")

with compare_tab:
    st.write("See all 6 models side by side.")
    target = st.radio("What do you want to compare?", TARGETS, format_func=NAMES.get, horizontal=True)
    unit = UNITS[target]
    data = all_models[all_models["target"] == target].copy()
    data["Day"] = data["date"].dt.strftime("%a %d %b")

    st.subheader("1. What does each model predict?")
    lines = alt.Chart(data).mark_line(point=True, strokeWidth=2.5).encode(
        x=alt.X("Day:N", sort=None, title=None, axis=alt.Axis(labelAngle=-45)),
        y=alt.Y("forecast:Q", title=unit, scale=alt.Scale(zero=False)),
        color=alt.Color("model:N", sort=MODELS, title="Model", legend=alt.Legend(orient="bottom", columns=3)),
        strokeDash=alt.StrokeDash("model:N", sort=MODELS, title="Model", legend=alt.Legend(orient="bottom", columns=3)),
        tooltip=["Day", "model", alt.Tooltip("forecast:Q", format=".2f")],
    )
    st.altair_chart(lines, width="stretch")
    wide = data.pivot(index="date", columns="model", values="forecast")[MODELS]
    wide.index = wide.index.strftime("%a %d %b")
    wide.index.name = "Day"
    st.dataframe(wide.round(2), width="stretch")
    if target == "temperature_mean":
        st.caption("Naive and SES give the same temperatures, so their lines sit on top of each other.")

    st.subheader("2. Which model made the smallest mistakes?")
    st.write("Each model was tested on 2024 and 2025. **Shorter bar = better.**")
    ranked = scores[scores["target"] == target].copy()
    ranked["Used?"] = ranked["selected_on_validation"].map({True: "Used in forecast", False: "Not used"})
    bars = alt.Chart(ranked).mark_bar().encode(
        x=alt.X("validation_MAE:Q", title=f"Average error, MAE ({unit})"),
        y=alt.Y("model:N", sort="x", title=None, axis=alt.Axis(labelLimit=200)),
        color=alt.Color("Used?:N", scale=alt.Scale(domain=["Used in forecast", "Not used"], range=["#27ae60", "#95a5a6"]), title=None),
        tooltip=["model", alt.Tooltip("validation_MAE:Q", format=".3f"), alt.Tooltip("validation_RMSE:Q", format=".3f")],
    )
    st.altair_chart(bars, width="stretch")
    table = ranked.sort_values("validation_MAE", kind="stable")[["model", "validation_MAE", "validation_RMSE"]]
    table.columns = ["Model", f"MAE ({unit})", f"RMSE ({unit})"]
    st.dataframe(table.round(3), hide_index=True, width="stretch")
    st.caption("MAE = the usual size of a mistake. RMSE = the same idea, but big mistakes count more.")
    if target == "temperature_mean":
        st.info("Naive and SES tie. Naive is used because it is simpler.")
    else:
        st.info("SES has the smallest average error, so it is used for rain.")
