# Lead data science lab

Three reproducible decision studies using synthetic data. Thresholds are illustrative business policies. No real customer information is used.

| Decision | Evidence | Next step |
|---|---|---|
| Hold the offer | Across 40,000 users, conversion rose from 11.80% to 13.03%. The 95% interval for lift was 0.584 to 1.876 percentage points. | At $25 contribution per conversion and $0.15 cost per exposed user, break-even lift is 0.60 points. The lower bound falls short. Design an independent follow-up before rollout. |
| Pilot the demand forecast | Ridge regression reduced daily mean absolute error from 13.33 to 9.85 units and beat the weekly baseline in all five windows. | Run in shadow mode and check stockouts and surplus separately before adjusting inventory. |
| Pause automated scoring | ROC AUC fell from 0.826 to 0.534 and Brier loss rose from 0.160 to 0.366. | Switch to manual review, check inputs and label quality, and validate a replacement on a later cohort. |

## Reproduce

Use an isolated Python environment. Run these commands in this directory.

    python -m pip install -r requirements.txt
    python studies.py
    python -m unittest -v

[Full metrics](results.json) include both treatment groups, the five forecast folds and the two monitoring cohorts. Each function in [studies.py](studies.py) takes a seed for sensitivity analysis.

## Assumptions and controls

- Experiment — independent Bernoulli outcomes with fixed sample size. Check the 50/50 split using an exact binomial test at 1%. The unpooled normal interval assumes large groups. Real deployment needs complaint and retention guardrails.
- Forecast — 420 simulated days, a linear trend and weekly seasonality. Each 28-day test block uses only earlier observations for fitting. The baseline repeats the last observed week. Pilot requires four wins and at least 10% lower mean error. Holidays and promotions are absent.
- Monitoring — independent training, reference and live cohorts. The simulation shifts both an input and its relationship to the label. A shift above half a training standard deviation triggers investigation. AUC loss above 0.05 triggers a pause once outcomes arrive. Input drift alone cannot establish performance loss.

## Interactive review
Open review.html locally in a browser to change contribution, offer cost, required forecast improvement and the monitoring threshold. The file embeds the metrics so it works offline. Rerunning studies.py updates the embedded results.
