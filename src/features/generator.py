import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

def generate_synthetic_data(num_samples=1000):
    """
    Generates synthetic data for the Career Escape Velocity model.
    """
    np.random.seed(42)
    random.seed(42)

    data = []
    for _ in range(num_samples):
        # Base "disengagement" factor (hidden variable driving everything)
        # 0 = Loving it, 1 = I'm outta here
        disengagement = np.random.beta(2, 2) 

        # Feature: LinkedIn Activity Score (0-100)
        # Highly correlated with disengagement
        linkedin_activity = int(np.clip(np.random.normal(disengagement * 80 + 10, 15), 0, 100))

        # Feature: Days Since Last Resume Update
        # Inversely correlated: High disengagement -> recently updated (low days)
        # Low disengagement -> not updated in ages (high days)
        if disengagement > 0.7:
             time_since_resume_update = int(np.random.exponential(14)) # Focused searching
        else:
             time_since_resume_update = int(np.random.normal(365, 100)) # Happy
        time_since_resume_update = max(0, time_since_resume_update)

        # Feature: Private Calendar Blocks (per week)
        calendar_private_blocks = int(np.random.poisson(disengagement * 5))

        # Feature: Slack Response Latency (minutes)
        slack_response_latency = int(np.random.normal(disengagement * 60 + 5, 10))
        slack_response_latency = max(1, slack_response_latency)

        # Feature: GitHub Commits on Weekend
        # High disengagement -> 0 commits
        # Low disengagement -> maybe some
        if disengagement > 0.6:
            github_commits_weekend = 0
        else:
            github_commits_weekend = int(np.random.poisson(1))

        # Feature: Salary Research Hits (count in browser history)
        salary_research_hits = int(np.random.poisson(disengagement * 10))

        # Target: Days Until Departure
        # High disengagement -> low days
        base_days = 365 * (1 - disengagement)
        days_until_departure = int(np.random.normal(base_days, 30))
        days_until_departure = max(1, days_until_departure)
        
        # Flight Risk Score (Derived for ground truth comparison, though model will predict days)
        # We can treat disengagement as a proxy for risk
        flight_risk_true = round(disengagement * 100, 1)

        data.append({
            "linkedin_activity": linkedin_activity,
            "days_since_resume_update": time_since_resume_update,
            "private_calendar_blocks": calendar_private_blocks,
            "slack_response_latency": slack_response_latency,
            "github_commits_weekend": github_commits_weekend,
            "salary_research_hits": salary_research_hits,
            "days_until_departure_target": days_until_departure,
            "flight_risk_true": flight_risk_true 
        })

    return pd.DataFrame(data)

if __name__ == "__main__":
    df = generate_synthetic_data()
    print(df.head())
    df.to_csv("train_data.csv", index=False)
