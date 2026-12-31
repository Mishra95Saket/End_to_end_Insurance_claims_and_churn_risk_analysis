# Insurance claims and churn risk

**Do higher premiums reliably identify policies with larger losses?** I used Python and pandas to examine 5,000 synthetic policies. The key distinction is between the dollar amount of claims and the share of premium those claims consume.

[Data generator](src/generate_synthetic_data.py) · [Analysis functions](src/business_questions.py) · [Run all four comparisons](run_analysis.py)

## Findings from the seeded sample

| Measure | Result | Interpretation |
| --- | --- | --- |
| Average annual claims by modeled smoking status | $582 vs. $381 | The simulation adds a premium surcharge and ties expected claims to premium. This difference reflects those assumptions. |
| Premium vs. loss ratio | Pearson correlation of −0.12 | Higher premiums are a weak indicator of the proportion paid out as claims. |
| Loss ratio above 75% | 39.8% in the East to 45.4% in the North | Regional rates use the number of policies in each region as the denominator. |
| Policies labeled as churned | 1,801 of 5,000 | The generator sets the churn flag when claims exceed 90% of premium. |

**Why the churn label matters.** A model that sees annual claims and premium could reconstruct the labeling rule. To test whether a claim predicts future cancellation, I would use only information available before renewal and evaluate against independently observed cancellations.

## Reproduce the results

```bash
git clone https://github.com/Mishra95Saket/End_to_end_Insurance_claims_and_churn_risk_analysis.git
cd End_to_end_Insurance_claims_and_churn_risk_analysis
python -m pip install -r requirements.txt
python -c "from pathlib import Path; Path('data/synthetic').mkdir(parents=True, exist_ok=True)"
python src/generate_synthetic_data.py
python run_analysis.py
```

The generator uses a fixed seed of 42. The runner reads the data path and high-loss threshold from [config.yaml](config.yaml). It prints counts by region. To calculate the regional percentages and churn count above, run this from the same folder.

```python
import pandas as pd

policies = pd.read_csv("data/synthetic/insurance_policies.csv")
above = policies["loss_ratio"] > 0.75
print(above.groupby(policies["region"]).mean().mul(100).round(1))
print(policies["churned"].sum())
```

## Scope

The data contains age, BMI, smoking status, region, annual premiums and annual claims. All policies are simulated. The results illustrate a pricing review workflow and should not be used to set premiums.

---

[Saket Mishra](https://github.com/Mishra95Saket) · [Project portfolio](https://sites.google.com/view/analystinsightimpact/project-page) · [LinkedIn](https://www.linkedin.com/in/saket-m/)
