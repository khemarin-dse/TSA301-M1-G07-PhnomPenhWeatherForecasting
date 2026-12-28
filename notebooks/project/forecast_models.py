"""Small, transparent statistical forecasting methods for TSA301 Group 07.
All parameters are fitted on the supplied training series only.
ARIMA and SARIMA use conditional least squares for restricted orders with q=Q=0.
"""
import numpy as np
import pandas as pd

MODELS = ['Naive', 'Seasonal Naive', 'SES', 'Seasonal Smoothing', 'ARIMA', 'SARIMA']
TARGETS = ['temperature_mean', 'rainfall']
FIRST_LEAD, LAST_LEAD, SEASON = 8, 14, 365

def forecast_keys(dates, cutoff):
    frames = []
    for lead in range(FIRST_LEAD, LAST_LEAD + 1):
        origins = dates - pd.Timedelta(days=lead)
        keep = origins >= cutoff
        frames.append(pd.DataFrame({'origin': origins[keep], 'date': dates[keep], 'lead': lead}))
    return pd.concat(frames, ignore_index=True).sort_values(['origin', 'lead']).reset_index(drop=True)

def fit_alpha(series):
    errors = {}
    for alpha in np.linspace(0.05, 1, 20):
        fitted = series.ewm(alpha=alpha, adjust=False).mean().shift(1)
        errors[alpha] = ((series - fitted) ** 2).mean()
    return float(min(errors, key=errors.get))

def fit_ar1(values):
    """Fit z[t] = intercept + phi*z[t-1] + error by ordinary least squares."""
    z = np.asarray(values, dtype=float)
    x = np.column_stack([np.ones(len(z)-1), z[:-1]])
    intercept, phi = np.linalg.lstsq(x, z[1:], rcond=None)[0]
    if abs(phi) >= 1:
        raise ValueError('Unstable fitted AR coefficient; review candidate on training only.')
    return float(intercept), float(phi)

def seasonal_states(values, alpha, gamma, initial_level, initial_season):
    """Additive level and seasonal indices (no trend), updated after each observed day."""
    y = np.asarray(values, dtype=float)
    level = initial_level
    season = initial_season.copy()
    levels = np.full(len(y), np.nan)
    seasonal = np.full(len(y), np.nan)
    fitted = np.full(len(y), np.nan)
    for t in range(2 * SEASON, len(y)):
        slot = t % SEASON
        old_season = season[slot]
        fitted[t] = level + old_season
        new_level = alpha * (y[t] - old_season) + (1-alpha) * level
        season[slot] = gamma * (y[t] - new_level) + (1-gamma) * old_season
        level = new_level
        levels[t], seasonal[t] = level, season[slot]
    return levels, seasonal, fitted

def fit_models(train, target):
    """Choose simple prespecified ARIMA orders; tune only SES/seasonal smoothing on training."""
    y = train.to_numpy(dtype=float)
    # Strong temperature persistence: first-difference candidate. Intermittent rainfall: no regular difference.
    d = 1 if target == 'temperature_mean' else 0
    z = np.diff(y) if d else y
    ar_intercept, ar_phi = fit_ar1(z)
    seasonal_diff = y[SEASON:] - y[:-SEASON]
    sar_intercept, sar_phi = fit_ar1(seasonal_diff)
    cycles = y[:2*SEASON].reshape(2, SEASON)
    initial_level = float(cycles[-1].mean())
    initial_season = (cycles - cycles.mean(axis=1, keepdims=True)).mean(axis=0)
    best = None
    for alpha in [0.05, 0.2, 0.5, 0.8]:
        for gamma in [0.05, 0.2, 0.5, 0.8]:
            _, _, fitted = seasonal_states(y, alpha, gamma, initial_level, initial_season)
            mse = np.nanmean((y - fitted)**2)
            if best is None or mse < best[0]:
                best = (mse, alpha, gamma)
    return {'target': target, 'ses_alpha': fit_alpha(train), 'd': d,
            'ar_intercept': ar_intercept, 'ar_phi': ar_phi,
            'sar_intercept': sar_intercept, 'sar_phi': sar_phi,
            'season_alpha': best[1], 'season_gamma': best[2],
            'initial_level': initial_level, 'initial_season': initial_season}

def forecasts(history, keys, fitted):
    """Forecast all candidates at the specified origins, without horizon actuals.
    State arrays are causal: at each origin only earlier/current observations contribute.
    history starts at the first training date, with contiguous daily observations.
    """
    dates = history.index
    y = history.to_numpy(dtype=float)
    if not dates.equals(pd.date_range(dates[0], dates[-1], freq='D')):
        raise ValueError('History must be complete and daily.')
    out = keys.copy().reset_index(drop=True)
    idx = dates.get_indexer(pd.DatetimeIndex(out['origin']))
    leads = out['lead'].to_numpy(int)
    if (idx < 3*SEASON).any() or (leads < 1).any() or (leads >= SEASON).any():
        raise ValueError('Invalid origin or lead for these candidates.')
    if not ((out['date']-out['origin']).dt.days.to_numpy() == leads).all():
        raise ValueError('Forecast dates do not match origins and leads.')
    out['Naive'] = y[idx]
    prev_year = pd.DatetimeIndex(out['date']) - pd.DateOffset(years=1)
    assert (prev_year <= pd.DatetimeIndex(out['origin'])).all()
    out['Seasonal Naive'] = history.reindex(prev_year).to_numpy()
    level = history.ewm(alpha=fitted['ses_alpha'], adjust=False).mean().to_numpy()
    out['SES'] = level[idx]
    levels, seasonal, _ = seasonal_states(y, fitted['season_alpha'], fitted['season_gamma'],
                                           fitted['initial_level'], fitted['initial_season'])
    out['Seasonal Smoothing'] = levels[idx] + seasonal[idx+leads-SEASON]
    # Conditional AR(1) on raw values or first differences for ARIMA(1,d,0).
    state = y[idx] - y[idx-1] if fitted['d'] else y[idx].copy()
    ar_pred = y[idx].copy()
    # SARIMA(1,0,0)(0,1,0)[365]: forecast annual differences, then undo seasonal differencing.
    sar_state = y[idx] - y[idx-SEASON]
    sar_pred = np.zeros(len(out))
    for step in range(1, int(leads.max())+1):
        state = fitted['ar_intercept'] + fitted['ar_phi'] * state
        ar_pred = ar_pred + np.where(leads >= step, state, 0) if fitted['d'] else np.where(leads == step, state, ar_pred)
        sar_state = fitted['sar_intercept'] + fitted['sar_phi'] * sar_state
        sar_pred = np.where(leads == step, sar_state + y[idx + step - SEASON], sar_pred)
    out['ARIMA'], out['SARIMA'] = ar_pred, sar_pred
    if fitted['target'] == 'rainfall':
        out[MODELS] = out[MODELS].clip(lower=0)
    assert out[MODELS].notna().all().all()
    return out

def training_residuals(train, target, fitted):
    """One-step training fitted errors (not multi-step validation errors)."""
    dates = train.index[3*SEASON+1:]
    keys = pd.DataFrame({'origin': dates-pd.Timedelta(days=1), 'date': dates, 'lead': 1})
    pred = forecasts(train, keys, fitted)
    return pd.DataFrame(train.reindex(dates).to_numpy()[:,None] - pred[MODELS].to_numpy(),
                        columns=MODELS, index=dates)

def settings_row(fitted):
    return {k:v for k,v in fitted.items() if k != 'initial_season'}

def calculate_scores(predictions, models=MODELS):
    rows = []
    for target, group in predictions.groupby('target'):
        for model in models:
            if group[model].notna().all():
                error = group['actual'] - group[model]
                rows.append({'target':target, 'unit':group['unit'].iloc[0], 'model':model,
                             'MAE':error.abs().mean(), 'RMSE':np.sqrt((error**2).mean())})
    return pd.DataFrame(rows)
