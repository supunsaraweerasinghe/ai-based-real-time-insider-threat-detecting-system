# # generate_test_data.py
# import pandas as pd
# import os
# from datetime import datetime, timedelta

# # Create test_data folder
# os.makedirs("test_data/normal", exist_ok=True)
# os.makedirs("test_data/suspicious", exist_ok=True)
# os.makedirs("test_data/malicious", exist_ok=True)

# # ============ NORMAL BEHAVIOR ============
# # Normal emails during work hours
# normal_emails = pd.DataFrame({
#     'user': ['alice', 'bob', 'charlie', 'david', 'eve'],
#     'pc': ['PC-01', 'PC-02', 'PC-03', 'PC-04', 'PC-05'],
#     'to': ['bob', 'charlie', 'david', 'eve', 'alice'],
#     'content': ['Meeting notes', 'Report draft', 'Quick update', 'Question about project', 'Thanks for help'],
#     'attachments': [0, 0, 0, 0, 0],
#     'date': ['2025-12-23 10:00:00', '2025-12-23 14:30:00', '2025-12-23 09:15:00', '2025-12-23 16:00:00', '2025-12-23 11:45:00'],
#     'size': [150, 200, 100, 180, 120]
# })

# normal_files = pd.DataFrame({
#     'user': ['alice', 'bob', 'charlie', 'david', 'eve'],
#     'filename': ['report.docx', 'presentation.pptx', 'data.xlsx', 'memo.pdf', 'image.png'],
#     'pc': ['PC-01', 'PC-02', 'PC-03', 'PC-04', 'PC-05'],
#     'size': [50000, 80000, 60000, 45000, 30000],
#     'date': ['2025-12-23 10:30:00', '2025-12-23 14:00:00', '2025-12-23 09:30:00', '2025-12-23 15:30:00', '2025-12-23 12:00:00']
# })

# normal_logons = pd.DataFrame({
#     'user': ['alice', 'bob', 'charlie', 'david', 'eve'],
#     'pc': ['PC-01', 'PC-02', 'PC-03', 'PC-04', 'PC-05'],
#     'hour': [9, 8, 10, 9, 8]
# })

# # Save normal data
# normal_emails.to_csv("test_data/normal/email.csv", index=False)
# normal_files.to_csv("test_data/normal/file.csv", index=False)
# normal_logons.to_csv("test_data/normal/logon.csv", index=False)

# # ============ SUSPICIOUS BEHAVIOR ============
# # Emails with some red flags
# suspicious_emails = pd.DataFrame({
#     'user': ['alice', 'bob', 'charlie', 'david', 'eve'],
#     'pc': ['PC-01', 'PC-02', 'PC-03', 'PC-04', 'PC-05'],
#     'to': ['external@gmail.com', 'competitor@company.com', 'personal@yahoo.com', 'bob', 'alice'],
#     'content': ['Confidential data attached', 'Company financials', 'Sensitive information', 'Normal message', 'Quick note'],
#     'attachments': [1, 1, 1, 0, 0],
#     'date': ['2025-12-23 22:30:00', '2025-12-23 18:45:00', '2025-12-23 23:15:00', '2025-12-23 14:00:00', '2025-12-23 10:30:00'],
#     'size': [5000, 8000, 12000, 200, 150]
# })

# suspicious_files = pd.DataFrame({
#     'user': ['rayan', 'mark', 'jean', 'noah', 'brian'],
#     'filename': ['confidential.zip', 'database_dump.sql', 'passwords.txt', 'budget.xlsx', 'code.py'],
#     'pc': ['PC-01', 'PC-02', 'PC-03', 'PC-04', 'PC-05'],
#     'size': [5000000, 10000000, 500000, 100000, 50000],
#     'date': ['2025-12-23 23:00:00', '2025-12-23 02:30:00', '2025-12-23 01:15:00', '2025-12-23 14:00:00', '2025-12-23 10:00:00']
# })

# suspicious_logons = pd.DataFrame({
#     'user': ['alice', 'bob', 'charlie', 'david', 'eve'],
#     'pc': ['PC-01', 'PC-02', 'PC-03', 'PC-04', 'PC-05'],
#     'hour': [23, 2, 1, 14, 10]
# })

# # Save suspicious data
# suspicious_emails.to_csv("test_data/suspicious/email.csv", index=False)
# suspicious_files.to_csv("test_data/suspicious/file.csv", index=False)
# suspicious_logons.to_csv("test_data/suspicious/logon.csv", index=False)

# # ============ MALICIOUS BEHAVIOR ============
# # Clear insider threat scenarios
# malicious_emails = pd.DataFrame({
#     'user': ['mallory', 'mallory', 'mallory', 'trent', 'trent'],
#     'pc': ['PC-10', 'PC-10', 'PC-10', 'PC-15', 'PC-15'],
#     'to': ['competitor@external.com', 'personal@gmail.com', 'hacker@dark.net', 'external@company.com', 'personal@yahoo.com'],
#     'content': ['All customer database attached', 'Company source code', 'Proprietary algorithms and trade secrets', 'Financial records Q4', 'Employee salary data'],
#     'attachments': [1, 1, 1, 1, 1],
#     'date': ['2025-12-23 03:15:00', '2025-12-23 02:45:00', '2025-12-23 01:30:00', '2025-12-23 04:00:00', '2025-12-23 03:30:00'],
#     'size': [25000, 50000, 30000, 20000, 15000]
# })

# malicious_files = pd.DataFrame({
#     'user': ['mallory', 'mallory', 'mallory', 'trent', 'trent'],
#     'filename': ['keylogger.exe', 'company_data_dump.zip', 'backdoor.exe', 'all_passwords.txt', 'customer_database.sql'],
#     'pc': ['PC-10', 'PC-10', 'PC-10', 'PC-15', 'PC-15'],
#     'size': [2500000, 50000000, 3000000, 100000, 80000000],
#     'date': ['2025-12-23 03:00:00', '2025-12-23 02:30:00', '2025-12-23 01:45:00', '2025-12-23 04:15:00', '2025-12-23 03:45:00']
# })

# malicious_logons = pd.DataFrame({
#     'user': ['mallory', 'mallory', 'mallory', 'trent', 'trent'],
#     'pc': ['PC-10', 'PC-10', 'PC-10', 'PC-15', 'PC-15'],
#     'hour': [3, 2, 1, 4, 3]
# })

# # Save malicious data
# malicious_emails.to_csv("test_data/malicious/email.csv", index=False)
# malicious_files.to_csv("test_data/malicious/file.csv", index=False)
# malicious_logons.to_csv("test_data/malicious/logon.csv", index=False)

# print("✓ Test datasets generated successfully!")
# print("\nGenerated files:")
# print("  - test_data/normal/ (5 normal activities each)")
# print("  - test_data/suspicious/ (5 suspicious activities each)")
# print("  - test_data/malicious/ (5 clear threats each)")

# generate_test_data.py (UPDATED for new logon format)
# - Adds "date" column for logon logs (your detector prefers deriving hour from date)
# - Keeps hour column too (safe)
# - Email/File unchanged, but still compatible with your detector

import pandas as pd
import os

# Create folders
os.makedirs("test_data/normal", exist_ok=True)
os.makedirs("test_data/suspicious", exist_ok=True)
os.makedirs("test_data/malicious", exist_ok=True)

BASE_DATE = pd.Timestamp("2025-12-23")

def make_dt(hour: int, minute: int = 0, second: int = 0):
    return (BASE_DATE + pd.Timedelta(hours=hour, minutes=minute, seconds=second)).strftime("%Y-%m-%d %H:%M:%S")

# =========================
# NORMAL BEHAVIOR
# =========================
normal_emails = pd.DataFrame({
    'user': ['alice', 'bob', 'charlie', 'david', 'eve'],
    'pc': ['PC-01', 'PC-02', 'PC-03', 'PC-04', 'PC-05'],
    'to': ['bob', 'charlie', 'david', 'eve', 'alice'],
    'content': ['Meeting notes', 'Report draft', 'Quick update', 'Question about project', 'Thanks for help'],
    'attachments': [0, 0, 0, 0, 0],
    'date': [make_dt(10), make_dt(14, 30), make_dt(9, 15), make_dt(16), make_dt(11, 45)],
    'size': [150, 200, 100, 180, 120]
})

normal_files = pd.DataFrame({
    'user': ['alice', 'bob', 'charlie', 'david', 'eve'],
    'filename': ['report.docx', 'presentation.pptx', 'data.xlsx', 'memo.pdf', 'image.png'],
    'pc': ['PC-01', 'PC-02', 'PC-03', 'PC-04', 'PC-05'],
    'size': [50000, 80000, 60000, 45000, 30000],
    'date': [make_dt(10, 30), make_dt(14), make_dt(9, 30), make_dt(15, 30), make_dt(12)]
})

# UPDATED: logon has BOTH date and hour
normal_logons = pd.DataFrame({
    'user': ['alice', 'bob', 'charlie', 'david', 'eve'],
    'pc': ['PC-01', 'PC-02', 'PC-03', 'PC-04', 'PC-05'],
    'date': [make_dt(9, 5), make_dt(8, 40), make_dt(10, 0), make_dt(9, 20), make_dt(8, 10)],
    'hour': [9, 8, 10, 9, 8]
})

normal_emails.to_csv("test_data/normal/email.csv", index=False)
normal_files.to_csv("test_data/normal/file.csv", index=False)
normal_logons.to_csv("test_data/normal/logon.csv", index=False)

# =========================
# SUSPICIOUS BEHAVIOR
# =========================
suspicious_emails = pd.DataFrame({
    'user': ['alice', 'bob', 'charlie', 'david', 'eve'],
    'pc': ['PC-01', 'PC-02', 'PC-03', 'PC-04', 'PC-05'],
    'to': ['external@gmail.com', 'competitor@company.com', 'personal@yahoo.com', 'bob', 'alice'],
    'content': ['Confidential data attached', 'Company financials', 'Sensitive information', 'Normal message', 'Quick note'],
    'attachments': [1, 1, 1, 0, 0],
    'date': [make_dt(22, 30), make_dt(18, 45), make_dt(23, 15), make_dt(14), make_dt(10, 30)],
    'size': [5000, 8000, 12000, 200, 150]
})

suspicious_files = pd.DataFrame({
    'user': ['rayan', 'mark', 'jean', 'noah', 'brian'],
    'filename': ['confidential.zip', 'database_dump.sql', 'passwords.txt', 'budget.xlsx', 'code.py'],
    'pc': ['PC-01', 'PC-02', 'PC-03', 'PC-04', 'PC-05'],
    'size': [5000000, 10000000, 500000, 100000, 50000],
    'date': [make_dt(23), make_dt(2, 30), make_dt(1, 15), make_dt(14), make_dt(10)]
})

# UPDATED: logon has BOTH date and hour
suspicious_logons = pd.DataFrame({
    'user': ['alice', 'bob', 'charlie', 'david', 'eve'],
    'pc': ['PC-01', 'PC-02', 'PC-03', 'PC-04', 'PC-05'],
    'date': [make_dt(23, 5), make_dt(2, 10), make_dt(1, 25), make_dt(14, 0), make_dt(10, 15)],
    'hour': [23, 2, 1, 14, 10]
})

suspicious_emails.to_csv("test_data/suspicious/email.csv", index=False)
suspicious_files.to_csv("test_data/suspicious/file.csv", index=False)
suspicious_logons.to_csv("test_data/suspicious/logon.csv", index=False)

# =========================
# MALICIOUS BEHAVIOR
# =========================
malicious_emails = pd.DataFrame({
    'user': ['mallory', 'mallory', 'mallory', 'trent', 'trent'],
    'pc': ['PC-10', 'PC-10', 'PC-10', 'PC-15', 'PC-15'],
    'to': ['competitor@external.com', 'personal@gmail.com', 'hacker@dark.net', 'external@company.com', 'personal@yahoo.com'],
    'content': ['All customer database attached', 'Company source code', 'Proprietary algorithms and trade secrets', 'Financial records Q4', 'Employee salary data'],
    'attachments': [1, 1, 1, 1, 1],
    'date': [make_dt(3, 15), make_dt(2, 45), make_dt(1, 30), make_dt(4, 0), make_dt(3, 30)],
    'size': [25000, 50000, 30000, 20000, 15000]
})

malicious_files = pd.DataFrame({
    'user': ['mallory', 'mallory', 'mallory', 'trent', 'trent'],
    'filename': ['keylogger.exe', 'company_data_dump.zip', 'backdoor.exe', 'all_passwords.txt', 'customer_database.sql'],
    'pc': ['PC-10', 'PC-10', 'PC-10', 'PC-15', 'PC-15'],
    'size': [2500000, 50000000, 3000000, 100000, 80000000],
    'date': [make_dt(3, 0), make_dt(2, 30), make_dt(1, 45), make_dt(4, 15), make_dt(3, 45)]
})

# UPDATED: logon has BOTH date and hour, plus UNSEEN identity rows to test LOF+encoders
malicious_logons = pd.DataFrame({
    'user': ['mallory', 'mallory', 'mallory', 'trent', 'trent', 'NEWUSER01', 'NEWUSER02'],
    'pc':   ['PC-10',   'PC-10',   'PC-10',   'PC-15', 'PC-15', 'PC-9999',  'PC-8888'],
    'date': [make_dt(3, 5), make_dt(2, 20), make_dt(1, 55), make_dt(4, 10), make_dt(3, 35), make_dt(2, 5), make_dt(3, 40)],
    'hour': [3, 2, 1, 4, 3, 2, 3]
})

malicious_emails.to_csv("test_data/malicious/email.csv", index=False)
malicious_files.to_csv("test_data/malicious/file.csv", index=False)
malicious_logons.to_csv("test_data/malicious/logon.csv", index=False)

print("✓ Test datasets generated successfully!")
print("\nGenerated files:")
print("  - test_data/normal/ (5 normal activities each)")
print("  - test_data/suspicious/ (5 suspicious activities each)")
print("  - test_data/malicious/ (5 clear threats each, incl. unseen logon identities)")
