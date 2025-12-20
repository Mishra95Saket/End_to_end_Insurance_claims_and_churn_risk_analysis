import pandas as pd
import yaml
from src.business_questions import *

with open("config.yaml") as f:
    config = yaml.safe_load(f)

df = pd.read_csv(config["data"]["synthetic_path"])

print("\nQ1: Claim costs by smoker segment")
print(segment_claim_costs(df))

print("\nQ2: Premium vs Risk correlation")
print(premium_vs_risk(df))

print("\nQ3: High loss ratio regions")
print(high_loss_ratio_segments(df, config["analysis"]["high_loss_ratio_threshold"]))

print("\nQ4: Claim impact on churn")
print(churn_drivers(df))
