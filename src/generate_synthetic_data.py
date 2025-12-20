import numpy as np
import pandas as pd

np.random.seed(42)

def generate_data(n=5000):
    age = np.random.randint(18, 80, n)
    bmi = np.random.normal(30, 6, n)
    smoker = np.random.choice(["yes", "no"], n, p=[0.2, 0.8])
    region = np.random.choice(["north", "south", "east", "west"], n)

    base_premium = 200 + age * 3 + bmi * 5
    smoker_surcharge = np.where(smoker == "yes", 400, 0)
    premium = base_premium + smoker_surcharge + np.random.normal(0, 100, n)

    claims = np.maximum(
        0,
        np.random.normal(premium * 0.6, 500, n)
    )

    churned = np.where(claims > premium * 0.9, 1, 0)

    df = pd.DataFrame({
        "age": age,
        "bmi": bmi,
        "smoker": smoker,
        "region": region,
        "annual_premium": premium.round(2),
        "annual_claims": claims.round(2),
        "churned": churned
    })

    df["loss_ratio"] = df["annual_claims"] / df["annual_premium"]

    return df

if __name__ == "__main__":
    df = generate_data()
    df.to_csv("data/synthetic/insurance_policies.csv", index=False)
