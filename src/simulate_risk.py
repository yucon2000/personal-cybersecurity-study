"""
Monte Carlo Simulation for Everyday Personal Cybersecurity Methodologies.
Evaluates Annualized Loss Expectancy (ALE), Breach Probability, and Net Risk Reduction
across Baseline, Moderate, and Full Implementation scenarios.
"""

import os
import numpy as np
import pandas as pd

SEED = 42
N_SIMULATIONS = 10000
N_HOUSEHOLDS = 500

def generate_synthetic_cohort(seed=SEED, n=N_HOUSEHOLDS):
    rng = np.random.default_rng(seed)
    df = pd.DataFrame({
        "household_id": [f"HH-{i:04d}" for i in range(1, n + 1)],
        "connected_devices": rng.integers(4, 18, size=n),
        "online_accounts": rng.integers(25, 140, size=n),
        "baseline_mfa": rng.binomial(1, 0.28, size=n),
        "baseline_pw_manager": rng.binomial(1, 0.22, size=n),
        "baseline_auto_patch": rng.binomial(1, 0.45, size=n),
        "baseline_backup": rng.binomial(1, 0.19, size=n),
        "baseline_dns_filter": rng.binomial(1, 0.08, size=n),
    })
    return df

def run_monte_carlo(params_df, n_sim=N_SIMULATIONS, seed=SEED):
    rng = np.random.default_rng(seed)
    records = []

    # Base annual incident probabilities per threat vector
    p_cred_stuffing = 0.24
    p_phishing = 0.19
    p_malware_unpatched = 0.14
    p_ransomware_loss = 0.06

    for _, row in params_df.iterrows():
        # Control effectiveness factors
        eff_cred = 1.0 - (0.85 * row["mfa_adoption_rate"] * row["password_manager_rate"])
        eff_phish = 1.0 - (0.78 * row["mfa_adoption_rate"] + 0.12 * row["dns_filtering_rate"])
        eff_mal = 1.0 - (0.82 * row["auto_patch_rate"] + 0.10 * row["dns_filtering_rate"])
        eff_ransom = 1.0 - (0.90 * row["encrypted_backup_rate"] * row["auto_patch_rate"])

        # Simulate annual incidents & financial/recovery impact (USD)
        inc_cred = rng.binomial(1, np.clip(p_cred_stuffing * eff_cred, 0.005, 1.0), n_sim)
        inc_phish = rng.binomial(1, np.clip(p_phishing * eff_phish, 0.005, 1.0), n_sim)
        inc_mal = rng.binomial(1, np.clip(p_malware_unpatched * eff_mal, 0.005, 1.0), n_sim)
        inc_ransom = rng.binomial(1, np.clip(p_ransomware_loss * eff_ransom, 0.002, 1.0), n_sim)

        loss_cred = inc_cred * rng.lognormal(mean=5.8, sigma=0.6, size=n_sim)
        loss_phish = inc_phish * rng.lognormal(mean=6.3, sigma=0.7, size=n_sim)
        loss_mal = inc_mal * rng.lognormal(mean=5.5, sigma=0.5, size=n_sim)
        loss_ransom = inc_ransom * rng.lognormal(mean=7.2, sigma=0.8, size=n_sim)

        total_loss = loss_cred + loss_phish + loss_mal + loss_ransom
        any_incident = ((inc_cred + inc_phish + inc_mal + inc_ransom) > 0).astype(float)

        records.append({
            "Scenario": row["scenario"],
            "Annual_Incident_Prob_Pct": round(any_incident.mean() * 100, 2),
            "Mean_ALE_USD": round(total_loss.mean(), 2),
            "Median_ALE_USD": round(np.median(total_loss), 2),
            "P95_ALE_USD": round(np.percentile(total_loss, 95), 2),
            "Annual_Direct_Cost_USD": row["annual_tool_cost_usd"],
            "Annual_Time_Cost_Hrs": row["annual_time_cost_hrs"],
        })

    return pd.DataFrame(records)

if __name__ == "__main__":
    os.makedirs("data", exist_ok=True)
    os.makedirs("results", exist_ok=True)

    cohort = generate_synthetic_cohort()
    cohort.to_csv("data/simulated_cohort_measurements.csv", index=False)

    params = pd.read_csv("data/baseline_survey_parameters.csv")
    summary = run_monte_carlo(params)
    summary.to_csv("results/summary_metrics.csv", index=False)
    print(summary.to_string(index=False))
