# Insurance Claims and Churn Risk Analysis

Which policyholders cost the most, do premiums keep up with risk, and do large claims go along with customers leaving? This project works through those questions on 5,000 simulated insurance policies.

## What it found

- **Smokers cost more.** Their claims averaged $582 a year against $381 for non-smokers, about 1.5 times as much.
- **Premium says little about loss ratio.** The two are only weakly related (a correlation of -0.12), so paying more doesn't mean much more or less of it goes back out in claims.
- **Region barely matters.** In every region, 40% to 45% of policies have a loss ratio above 0.75.
- **Churn follows large claims, by design.** The simulation marks a policy as churned once its claims pass 90% of the premium. That result shows the rule working, not a discovery.

## The data

All 5,000 policies are made up. The columns are inspired by a public insurance dataset on Kaggle: age, BMI, smoker, region, annual premium, annual claims, loss ratio and churn. Synthetic data makes it possible to include loss ratios and churn, which public datasets rarely have.

## Run it

```bash
git clone https://github.com/Mishra95Saket/End_to_end_Insurance_claims_and_churn_risk_analysis.git
cd End_to_end_Insurance_claims_and_churn_risk_analysis
pip install -r requirements.txt
mkdir -p data/synthetic
python src/generate_synthetic_data.py
python run_analysis.py
```

On Windows, use `mkdir data\synthetic` for the fourth line. The random seed is fixed, so you'll get the same numbers.

## Files

| File | What it does |
| --- | --- |
| `src/generate_synthetic_data.py` | Creates the 5,000 policies |
| `src/business_questions.py` | One function for each question |
| `run_analysis.py` | Runs all four and prints the answers |
| `config.yaml` | File path and the loss ratio cutoff |

## Next steps

- Replace the built-in churn rule with a model that has to learn it
- Add a fraud flag
- Test how price changes would affect loss ratios
- Build a Tableau or Power BI dashboard
