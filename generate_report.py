# generate_report.py
import pandas as pd
import os
from datetime import datetime

def generate_evaluation_report():
    """Generate a comprehensive evaluation report"""
    
    if not os.path.exists("mitigation_log.csv"):
        print("No mitigation log found. Run tests first.")
        return
    
    df = pd.read_csv("mitigation_log.csv")
    
    report = f"""
{'='*80}
INSIDER THREAT DETECTION SYSTEM - EVALUATION REPORT
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
{'='*80}

DETECTION STATISTICS:
--------------------
Total Alerts: {len(df)}
HIGH Severity: {len(df[df['severity'] == 'HIGH'])}
MEDIUM Severity: {len(df[df['severity'] == 'MEDIUM'])}
LOW Severity: {len(df[df['severity'] == 'LOW'])}

RISK SCORE ANALYSIS:
-------------------
Average Risk Score: {df['risk'].astype(float).mean():.3f}
Highest Risk: {df['risk'].astype(float).max():.3f}
Lowest Risk: {df['risk'].astype(float).min():.3f}

MITIGATION ACTIONS:
------------------
Emails Sent: {len(df[df['action'] == 'Email Sent'])}
Logged Only: {len(df[df['action'] == 'Logged'])}

TOP USERS BY ALERTS:
-------------------
"""
    
    user_counts = df['user'].value_counts().head(5)
    for user, count in user_counts.items():
        report += f"{user}: {count} alerts\n"
    
    # Save report
    with open(f"evaluation_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt", "w") as f:
        f.write(report)
    
    print(report)
    print("\n✓ Report saved successfully!")

if __name__ == "__main__":
    generate_evaluation_report()