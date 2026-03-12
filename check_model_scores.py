# check_model_scores.py
import pandas as pd
import numpy as np
import joblib
from detector import preprocess_email_data, preprocess_file_data, preprocess_logon_data

# Load models
EMAIL_MODEL = joblib.load("models/email_model.pkl")
FILE_MODEL = joblib.load("models/file_model.pkl")
LOGON_MODEL = joblib.load("models/logon_model.pkl")

print("="*60)
print("MODEL SCORE DISTRIBUTION ANALYSIS")
print("="*60)

# Test normal email data
df = pd.read_csv("test_data/normal/email.csv")
df = preprocess_email_data(df)

scores = []
for idx, row in df.iterrows():
    features = np.array([[
        row['user_enc'], row['pc_enc'], row['to_enc'],
        row['size'], row['content_length'], row['has_attachment'],
        row['hour'], row['is_night']
    ]])
    score = EMAIL_MODEL.decision_function(features)[0]
    scores.append(score)

print(f"\nNORMAL Email Scores (decision_function):")
print(f"  Min: {min(scores):.4f}")
print(f"  Max: {max(scores):.4f}")
print(f"  Mean: {np.mean(scores):.4f}")
print(f"  Scores: {[f'{s:.4f}' for s in scores]}")

# Test malicious email data
df_mal = pd.read_csv("test_data/malicious/email.csv")
df_mal = preprocess_email_data(df_mal)

scores_mal = []
for idx, row in df_mal.iterrows():
    features = np.array([[
        row['user_enc'], row['pc_enc'], row['to_enc'],
        row['size'], row['content_length'], row['has_attachment'],
        row['hour'], row['is_night']
    ]])
    score = EMAIL_MODEL.decision_function(features)[0]
    scores_mal.append(score)

print(f"\nMALICIOUS Email Scores (decision_function):")
print(f"  Min: {min(scores_mal):.4f}")
print(f"  Max: {max(scores_mal):.4f}")
print(f"  Mean: {np.mean(scores_mal):.4f}")
print(f"  Scores: {[f'{s:.4f}' for s in scores_mal]}")

print(f"\n{'='*60}")
print(f"RECOMMENDATION:")
print(f"{'='*60}")

normal_mean = np.mean(scores)
malicious_mean = np.mean(scores_mal)

if abs(normal_mean - malicious_mean) < 0.1:
    print("⚠ WARNING: Scores are too similar!")
    print("   Your model cannot distinguish normal from malicious well.")
    print("   Consider retraining with different parameters.")
else:
    print("✓ Good separation between normal and malicious.")
    optimal_threshold = (normal_mean + malicious_mean) / 2
    print(f"   Optimal threshold: {0.5 - optimal_threshold:.3f}")