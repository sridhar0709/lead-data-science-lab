# Lead data science lab

Three reproducible decision studies using synthetic data. Thresholds are illustrative business policies. No real customer information is used.

| Decision | Evidence | Next step |
|---|---|---|
| Hold the offer | Across 40,000 users, conversion rose from 11.80% to 13.03%. The 95% interval for lift was 0.584 to 1.876 percentage points. | At $25 contribution per conversion and $0.15 cost per exposed user, break-even lift is 0.60 points. The lower bound falls short. Design an independent follow-up before rollout. |
| Pilot the demand forecast | Ridge regression reduced daily mean absolute error from 13.33 to 9.85 units and beat the weekly baseline in all five windows. | Run in shadow mode and check stockouts and surplus separately before adjusting inventory. |
| Pause automated scoring | ROC AUC fell from 0.826 to 0.534 and Brier loss rose from 0.160 to 0.366. | Switch to manual review, check inputs and label quality, and validate a replacement on a later cohort. |

## Independent projects

- [Offer experiment](https://github.com/sridhar0709/offer-experiment)
- [Demand forecasting](https://github.com/sridhar0709/demand-forecasting)
- [Model drift monitoring](https://github.com/sridhar0709/model-drift-monitoring)
## Interactive review

Open review.html in a browser. The dashboard works offline, including all four adjustable assumptions. Run **node test_review.cjs** to check the default and alternative decisions.

To refresh the snapshot, clone the three linked repositories alongside this directory. Run study.py in each repository using its own requirements, then **python refresh.py** here. The dashboard reads the three local results.json files. No network or credentials are required for the refresh.
