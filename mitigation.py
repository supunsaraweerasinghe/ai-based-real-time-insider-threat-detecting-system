import csv
import os
from datetime import datetime
import yagmail
import pandas as pd
from mapping_manager import store_mapping


ADMIN_EMAIL = "Supunsara.dw@gmail.com"
SENDER_EMAIL = "sarahfalcon.cybertech@gmail.com"
SENDER_PASSWORD = "hgjx mopj mtsi omyb"

MITIGATION_LOG = "mitigation_log.csv"


def ensure_log_header():
    if not os.path.exists(MITIGATION_LOG):
        with open(MITIGATION_LOG, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([
                "timestamp", "user", "severity", "risk",
                "explanation", "action"
            ])


def send_email_alert(user, severity, risk, explanation):
    subject = f"[ALERT] Insider Threat Detected: {user}"
    body = f"""
User: {user}
Severity: {severity}
Risk Score: {risk:.2f}
Reason: {explanation}
Timestamp: {datetime.now()}
"""
    yag = yagmail.SMTP(SENDER_EMAIL, SENDER_PASSWORD)
    yag.send(ADMIN_EMAIL, subject, body)
from privacy import hash_user
from mapping_manager import store_mapping


def handle_mitigation(user, severity, risk, explanation):
    ensure_log_header()

    hashed_user = store_mapping(user)

    action = "Logged"
    if severity == "HIGH":
        send_email_alert(hashed_user, severity, risk, explanation)
        action = "Email Sent"

    with open(MITIGATION_LOG, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            datetime.now(), hashed_user, severity,
            f"{risk:.2f}", explanation, action
        ])

    return action

def export_mitigation_log():
    if not os.path.exists(MITIGATION_LOG):
        print("[INFO] No mitigation log found to export.")
        return

    df = pd.read_csv(MITIGATION_LOG)

    # Hash usernames for privacy
    df["user"] = df["user"].apply(store_mapping)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    export_file = f"mitigation_log_export_{timestamp}.csv"

    df.to_csv(export_file, index=False)
    print(f"[INFO] Mitigation log exported successfully as '{export_file}'")
