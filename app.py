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

# -------------------------------------------------------------------
# Professional interface styling
# -------------------------------------------------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

:root {
    --ink: #172033;
    --muted: #64748b;
    --brand: #176b87;
    --brand-dark: #104e66;
    --surface: #ffffff;
    --line: #e5edf2;
}
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}
.stApp {
    background: linear-gradient(180deg, #f4f8fb 0%, #f8fafc 42%, #f4f7fa 100%);
    color: var(--ink);
}
.block-container {
    max-width: 1180px;
    padding-top: 2.2rem;
    padding-bottom: 3rem;
}
h1, h2, h3 {
    color: var(--ink);
    letter-spacing: -0.035em;
}
h1 { font-weight: 800; }
h2, h3 { font-weight: 700; }
[data-testid="stHeader"] { background: rgba(244,248,251,.86); }
[data-testid="stMetric"] {
    background: var(--surface);
    border: 1px solid var(--line);
    border-radius: 18px;
    padding: 20px 22px;
    box-shadow: 0 8px 24px rgba(23, 48, 68, .045);
}
[data-testid="stMetricLabel"] p {
    color: var(--muted);
    font-weight: 600;
}
[data-testid="stMetricValue"] {
    color: var(--brand-dark);
    font-weight: 800;
}
.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
    background: #eaf1f5;
    padding: 7px;
    border-radius: 14px;
}
.stTabs [data-baseweb="tab"] {
    height: 44px;
    padding: 0 18px;
    border-radius: 10px;
    color: #526476;
    font-weight: 650;
}
.stTabs [aria-selected="true"] {
    background: white !important;
    color: var(--brand-dark) !important;
    box-shadow: 0 2px 8px rgba(20, 50, 70, .08);
}
.stButton button, .stDownloadButton button {
    border-radius: 10px;
    font-weight: 650;
}
div[data-testid="stAlert"] {
    border-radius: 14px;
    border: 1px solid rgba(23,107,135,.12);
}
div[data-testid="stSelectbox"] label,
div[data-testid="stRadio"] label {
    color: #334155;
    font-weight: 650;
}
div[data-testid="stDataFrame"] {
    border: 1px solid var(--line);
    border-radius: 14px;
    overflow: hidden;
}
hr {
    border-color: #e2eaf0;
}
.hero {
    background: linear-gradient(120deg, #123e56 0%, #176b87 58%, #2a91a0 100%);
    border-radius: 24px;
    padding: 30px 34px;
    color: white;
    margin: 0 0 24px 0;
    box-shadow: 0 16px 36px rgba(18, 62, 86, .16);
}
.hero-kicker {
    color: #bce7ed;
    text-transform: uppercase;
    letter-spacing: .14em;
    font-size: .72rem;
    font-weight: 800;
    margin-bottom: 9px;
}
.hero h1 {
    color: white !important;
    font-size: clamp(2rem, 4vw, 2.8rem);
    margin: 0 0 8px 0;
    line-height: 1.12;
}
.hero p {
    color: #e2f2f5;
    font-size: 1rem;
    margin: 0;
    max-width: 700px;
}
.section-kicker {
    color: var(--brand);
    font-size: .72rem;
    font-weight: 800;
    letter-spacing: .13em;
    text-transform: uppercase;
    margin-bottom: -8px;
}
div[data-testid="stCaptionContainer"] p {
    color: var(--muted);
}
@media (max-width: 700px) {
    .block-container { padding: 1.1rem 1rem 2rem; }
    .hero { padding: 24px 22px; border-radius: 18px; }
    .stTabs [data-baseweb="tab"] { padding: 0 10px; }
}
.week { display: grid; grid-template-columns: repeat(auto-fit, minmax(105px, 1fr)); gap: 10px; margin-bottom: 8px; }
.day-card { background: var(--surface); border: 1px solid var(--line); border-radius: 14px; padding: 14px 8px; text-align: center; color: var(--ink); }
.day-card .name { font-size: .8rem; font-weight: 700; color: var(--muted); }
.day-card .icon { font-size: 1.8rem; margin: 4px 0; }
.day-card .temp { font-size: 1.15rem; font-weight: 800; color: var(--brand-dark); }
.day-card .rain { font-size: .78rem; color: var(--muted); }
</style>
""", unsafe_allow_html=True)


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


def soft_style(graph):
    """White background with soft blue-grey text and lines, so nothing on a graph is black."""
    return (
        graph.configure(background="#ffffff")
        .configure_view(stroke=None)
        .configure_axis(
            labelColor="#64748b", titleColor="#176b87",
            gridColor="#e5edf2", domainColor="#cbd5e1", tickColor="#cbd5e1",
        )
        .configure_legend(labelColor="#64748b", titleColor="#176b87")
    )


def chart(data, title, unit, color):
    """Dots for expected values, bars for the likely range."""
    table = data.reset_index()
    table["Day"] = table["date"].dt.strftime("%a %d %b")
    base = alt.Chart(table).encode(x=alt.X("Day:N", sort=None, title=None, axis=alt.Axis(labelAngle=0, labelOverlap=True)))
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
    st.altair_chart(soft_style((likely + expected).properties(height=320)), width="stretch", theme=None)
    st.caption("Dot = expected value. Shaded bar = the likely range.")


st.markdown("""
<div class="hero">
  <div class="hero-kicker">TSA301 · Group 07</div>
  <h1>Phnom Penh Weather Forecast</h1>
  <p>Daily temperature and rain forecast, with advice on whether to take an umbrella.</p>
</div>
""", unsafe_allow_html=True)

if not FORECAST_FILE.exists():
    st.error("Forecast file not found. Put app.py in the main project folder, next to the results folder.")
    st.stop()

temp, rain = load_forecast()
dates = list(temp.index)
today = pd.Timestamp.now(tz="Asia/Bangkok").normalize().tz_localize(None)

forecast_tab, compare_tab, models_tab = st.tabs(["🌦️ Forecast", "⚖️ Compare models", "📚 About the models"])

with forecast_tab:
    if today > dates[-1]:
        st.warning(f"These forecasts ended on {dates[-1]:%d %B %Y}. They are old and do not describe today's weather.")

    start = today if today in dates else dates[0]
    picked_day = st.pills("Tap a day", dates, default=start, format_func=lambda d: f"{d:%a %d %b}")
    day = start if picked_day is None else picked_day

    t, r = temp.loc[day], rain.loc[day]
    icon, words, advice = describe_rain(r["forecast"], r["upper_80"])

    st.header(f"{icon} {words}")
    st.caption(f"{day:%A, %d %B %Y}" + (" · Today" if day == today else ""))

    left, right = st.columns(2)
    with left:
        st.metric("🌡️ Average temperature", f"{t['forecast']:.1f} °C")
        st.caption(f"Likely {t['lower_80']:.1f} to {t['upper_80']:.1f} °C (day and night average)")
    with right:
        st.metric("💧 Total rain", f"{r['forecast']:.1f} mm")
        st.caption(f"Likely {r['lower_80']:.1f} to {r['upper_80']:.1f} mm")

    st.info(advice)

    st.divider()
    st.markdown('<div class="section-kicker">7-day outlook</div>', unsafe_allow_html=True)
    st.header("The week ahead")
    cards = ""
    for d in dates:
        day_icon = describe_rain(rain.loc[d, "forecast"], rain.loc[d, "upper_80"])[0]
        cards += (
            f'<div class="day-card"><div class="name">{d:%a %d}</div><div class="icon">{day_icon}</div>'
            f'<div class="temp">{temp.loc[d, "forecast"]:.1f}°C</div>'
            f'<div class="rain">{rain.loc[d, "forecast"]:.1f} mm rain</div></div>'
        )
    st.markdown(f'<div class="week">{cards}</div>', unsafe_allow_html=True)
    temp_tab, rain_tab, table_tab = st.tabs(["Temperature chart", "Rain chart", "Table"])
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
- **Models used:** Naive for temperature and SES for rain, chosen for their small average error on 2024-2025 data.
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
    st.markdown('<div class="section-kicker">Model library</div>', unsafe_allow_html=True)
    st.subheader("Understand the forecasting methods")
    st.write("Explore how each model works, where it performs well, and where its limitations matter.")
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
    st.markdown('<div class="section-kicker">Performance analysis</div>', unsafe_allow_html=True)
    st.subheader("Compare the six forecasting models")
    st.write("Review forecast differences and validation errors to understand each model’s performance.")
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
    st.altair_chart(soft_style(lines), width="stretch", theme=None)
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
    st.altair_chart(soft_style(bars), width="stretch", theme=None)
    table = ranked.sort_values("validation_MAE", kind="stable")[["model", "validation_MAE", "validation_RMSE"]]
    table.columns = ["Model", f"MAE ({unit})", f"RMSE ({unit})"]
    st.dataframe(table.round(3), hide_index=True, width="stretch")
    st.caption("MAE = the usual size of a mistake. RMSE = the same idea, but big mistakes count more.")
    if target == "temperature_mean":
        st.info("Naive and SES tie. Naive is used because it is simpler.")
    else:
        st.info("SES has the smallest average error, so it is used for rain.")


st.markdown("""
<div style="margin-top: 34px; padding: 18px 4px 4px; border-top: 1px solid #e2eaf0;
            color: #718096; font-size: .82rem; text-align: center;">
  <strong style="color:#365568;">Phnom Penh Weather Forecast</strong>
  &nbsp;·&nbsp; TSA301 Group 07
  <br>Academic forecasting project · Use official weather services for safety alerts.
</div>
""", unsafe_allow_html=True)