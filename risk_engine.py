# risk_engine.py
# This file combines multiple anomaly scores
# and assigns a severity level

def calculate_risk(logon_score, file_score, email_score):
    # Weighted risk fusion
    risk = abs(logon_score)*0.4 + abs(file_score)*0.35 + abs(email_score)*0.25

    if risk > 0.8:
        return "HIGH", risk
    elif risk > 0.5:
        return "MEDIUM", risk
    else:
        return "LOW", risk
