### @author-Saket Mishra

# Insurance Customer & Claims Analysis

## Objective
Analyze insurance policy data to identify cost drivers, pricing effectiveness,
risk concentration, and churn signals.

## Key Business Questions
1. Which customer segments drive the highest claim costs?
2. Are premiums aligned with risk?
3. Where do high loss ratio policies cluster?
4. Do large claims increase churn risk?

## Data
- Synthetic insurance policy dataset (5,000 policies)
- Inspired by Kaggle insurance dataset

## Key Findings
- Smokers generate ~2x higher claims on average
- Premiums and loss ratio show weak correlation → pricing leakage
- Certain regions concentrate high loss ratios
- Customers with large claims are significantly more likely to churn

## Why Synthetic Data?
Synthetic data allows modeling realistic insurance economics
(loss ratios, churn triggers) not present in public datasets.

## Next Steps
- Build logistic regression churn model
- Add fraud risk flag
- Simulate pricing changes
- Create dashboard (Tableau / Power BI)
- Add policy tenure and claim frequency

## How to Run
```bash
pip install -r requirements.txt
python src/generate_synthetic_data.py
python run_analysis.py

