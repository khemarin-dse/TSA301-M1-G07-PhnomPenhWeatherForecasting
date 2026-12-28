# Learning resources

- [NASA POWER - weather and solar data](https://power.larc.nasa.gov/data-access-viewer/): Choose a location, dates and frequency; verify units and missing data.
- [World Bank - commodity prices](https://thedocs.worldbank.org/en/doc/74e8be41ceb20fa0da750cda2f6b9e4e-0050012026/world-bank-commodities-price-data-the-pink-sheet): Look for historical monthly series, not only the latest report.
- [Open Power System Data - energy](https://data.open-power-system-data.org/time_series/): Electricity load, wind and solar series; select one region and target.
- [UCI Bike Sharing - transportation](https://archive.ics.uci.edu/dataset/275/bike-sharing-dataset): Historical hourly or daily bike rental counts; check time index.
- [OpenAQ Explorer - air quality](https://explore.openaq.org/getting-started): Check coverage, station, pollutant, units and data access conditions.
- [Forecasting: Principles and Practice (3rd ed.)](https://otexts.com/fpp3/toolbox.html): Hyndman & Athanasopoulos: baseline methods, evaluation and time series cross-validation.
- [Statsmodels - exponential smoothing](https://www.statsmodels.org/stable/examples/notebooks/generated/exponential_smoothing.html): Python implementation examples; start with SES.
- [GitHub - create and manage repositories](https://docs.github.com/en/repositories/creating-and-managing-repositories): Repository setup and collaborator access.


## Resources used for the final weather project
- [Open-Meteo Historical Weather API](https://open-meteo.com/en/docs/historical-weather-api) and [terms](https://open-meteo.com/en/terms). Data attribution: Open-Meteo, ERA5 (ECMWF/Copernicus Climate Change Service); see data README.
- Lecturer TSA301 Final Project Guide v9, Project Scaffold v9, Week 12 Practical Forecasting and Final Project Completion Workshop.
- [FPP3 time series graphics](https://otexts.com/fpp3/graphics.html), forecasting toolbox and [exponential smoothing](https://otexts.com/fpp3/expsmooth.html); FPP ARIMA concepts and lecturer FPP2 materials.
- [pandas time series tutorial](https://pandas.pydata.org/docs/getting_started/intro_tutorials/09_timeseries.html); statsmodels learning examples; [GitHub tutorial](https://docs.github.com/en/get-started/using-github/hello-world).

The actual restricted ARIMA/SARIMA and seasonal smoothing methods are implemented in forecast_models.py, not copied from a third-party notebook. ChatGPT assisted with drafting code and documentation, teaching explanations, development checks and technical verification of final supplied results. Group members ran the actual notebooks, should confirm code and results, and record real individual work. No fictional learning-package data is included.
