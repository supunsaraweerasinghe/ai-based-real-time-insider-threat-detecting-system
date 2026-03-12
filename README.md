AI-Based Real-Time Insider Threat Detection System
Overview

This project is a lightweight AI-based insider threat detection system that analyzes organizational activity logs to identify suspicious insider behavior in real time.

The system combines machine learning anomaly detection with rule-based security analysis to generate explainable alerts and automatically perform mitigation actions.

It is designed to demonstrate how modern security monitoring systems can detect insider threats while maintaining privacy and operational efficiency.

Key Features
Real-Time Threat Detection

Monitors incoming log files and detects suspicious activities instantly.

Hybrid AI Detection

Uses a combination of machine learning and security rules to improve detection accuracy.

Explainable Alerts

Each alert includes a clear explanation of why the activity was flagged, helping analysts understand the threat.

Example:

ALERT | User: a8cb8ddfc5 | Severity: HIGH
Risk Score: 0.71
Reason: Email sent at night; Email contains attachment
Risk Scoring System

Each event is assigned a risk score between 0 and 1 based on anomaly detection and rule-based indicators.

Severity levels are determined using thresholds:

Risk Score	Severity
≥ 0.62	HIGH
≥ 0.50	MEDIUM
≥ 0.38	LOW
Automatic Mitigation

When high-risk threats are detected, the system can automatically perform actions such as:

Sending security alert emails

Logging the incident for investigation

Privacy-Preserving Monitoring

User identities are hashed to protect employee privacy during monitoring.

Example:

Real user: alice
Displayed user: a8cb8ddfc5

Only authorized administrators can map the hashed IDs back to real users.

Audit Logging

All detected incidents are stored in a mitigation log with:

timestamp

user

severity

risk score

explanation

action taken

Logs can also be exported as a report.

System Architecture

The system processes three types of logs:

Email activity logs

File access logs

User logon logs

Workflow:

Log Data
   ↓
Feature Extraction
   ↓
AI Anomaly Detection Model
   ↓
Rule-Based Security Checks
   ↓
Hybrid Risk Score Calculation
   ↓
Severity Classification
   ↓
Alert Generation + Mitigation
Technologies Used

Python

Pandas

Scikit-learn

Local Outlier Factor (LOF)

Command Line Interface (CLI)

Project Structure
insider_cli/
│
├── cli.py
├── models/
│   ├── lof_model.pkl
│
├── logs/
│   ├── email_logs.csv
│   ├── file_logs.csv
│   └── logon_logs.csv
│
├── realtime_logs/
│
├── mitigation_log.csv
│
├── requirements.txt
└── README.md
How to Run the System
1 Install dependencies
pip install -r requirements.txt
2 Run the CLI tool
python cli.py
3 Choose an option
1 - Scan existing logs
2 - Start real-time monitoring
3 - View mitigation log
4 - Export mitigation report
5 - Exit
Example Output
ALERT | User: cbcd6f0c8e | Severity: HIGH
Risk Score: 0.71
Reason: Large file accessed; File accessed at unusual hour
Action taken: Email Sent
Research Contribution

Many insider threat detection systems in research focus only on offline analysis or complex deep learning models.

This project focuses on a practical and deployable approach with:

real-time monitoring

lightweight architecture

explainable detection

automatic mitigation

privacy preservation

This makes the system suitable for Security Operations Center (SOC) environments.

Limitations

Uses synthetic or simulated log datasets

Designed as a prototype demonstration system

Thresholds may require tuning for real-world deployment

Future Improvements

Possible future enhancements include:

integration with SIEM platforms

dashboard-based monitoring

adaptive threshold tuning

additional log sources

advanced deep learning models

role-based access control for investigations

Author

Supunsara Dulmini Weerasinghe
BSc (Hons) Cyber Security