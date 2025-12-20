import pandas as pd

def segment_claim_costs(df):
    return df.groupby("smoker")["annual_claims"].mean()

def premium_vs_risk(df):
    return df[["annual_premium", "loss_ratio"]].corr()

def high_loss_ratio_segments(df, threshold):
    return df[df["loss_ratio"] > threshold].groupby("region").size()

def churn_drivers(df):
    return df.groupby("churned")["annual_claims"].mean()
