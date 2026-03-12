# # evaluate_system.py
# import pandas as pd
# import os
# from detector import scan_email, scan_file, scan_logon
# from colorama import init, Fore, Style

# init(autoreset=True)

# def evaluate_category(category_name, folder_path, expected_severity):
#     """Evaluate detection performance for a specific category"""
#     print(Fore.CYAN + f"\n{'='*80}")
#     print(Fore.CYAN + f"Testing: {category_name.upper()}")
#     print(Fore.CYAN + f"Expected Behavior: {expected_severity}")
#     print(Fore.CYAN + f"{'='*80}\n")
    
#     results = {
#         'total_logs': 0,
#         'detected': 0,
#         'high_alerts': 0,
#         'medium_alerts': 0,
#         'low_alerts': 0,
#         'missed': 0
#     }
    
#     # Test each log type
#     for log_type in ['email.csv', 'file.csv', 'logon.csv']:
#         file_path = os.path.join(folder_path, log_type)
        
#         if not os.path.exists(file_path):
#             continue
        
#         print(Fore.YELLOW + f"\n📁 Testing {log_type}...")
        
#         # Get number of entries
#         df_input = pd.read_csv(file_path)
#         num_entries = len(df_input)
#         results['total_logs'] += num_entries
        
#         # Scan the file
#         if log_type == 'email.csv':
#             df_results = scan_email(file_path)
#         elif log_type == 'file.csv':
#             df_results = scan_file(file_path)
#         elif log_type == 'logon.csv':
#             df_results = scan_logon(file_path)
        
#         # Count detections
#         num_detected = len(df_results)
#         results['detected'] += num_detected
#         results['missed'] += (num_entries - num_detected)
        
#         if not df_results.empty:
#             results['high_alerts'] += len(df_results[df_results['severity'] == 'HIGH'])
#             results['medium_alerts'] += len(df_results[df_results['severity'] == 'MEDIUM'])
#             results['low_alerts'] += len(df_results[df_results['severity'] == 'LOW'])
            
#             # Display results
#             for _, row in df_results.iterrows():
#                 color = Fore.RED if row['severity'] == 'HIGH' else \
#                         Fore.YELLOW if row['severity'] == 'MEDIUM' else Fore.GREEN
                
#                 print(color + f"  ⚠ {row['severity']}: {row['user']} - Risk: {row['risk']:.2f}")
#                 print(Fore.WHITE + f"     {row['explanation']}")
#         else:
#             print(Fore.GREEN + "  ✓ No threats detected")
    
#     return results


# def calculate_metrics(results, expected_threat_level):
#     """Calculate performance metrics"""
#     print(Fore.CYAN + f"\n{'='*80}")
#     print(Fore.CYAN + "SUMMARY METRICS")
#     print(Fore.CYAN + f"{'='*80}\n")
    
#     total = results['total_logs']
#     detected = results['detected']
    
#     # Detection rate
#     detection_rate = (detected / total * 100) if total > 0 else 0
    
#     print(Fore.WHITE + f"Total Logs Analyzed: {total}")
#     print(Fore.GREEN + f"Threats Detected: {detected}")
#     print(Fore.RED + f"Missed: {results['missed']}")
#     print(Fore.YELLOW + f"Detection Rate: {detection_rate:.1f}%\n")
    
#     print(Fore.RED + f"HIGH Severity Alerts: {results['high_alerts']}")
#     print(Fore.YELLOW + f"MEDIUM Severity Alerts: {results['medium_alerts']}")
#     print(Fore.GREEN + f"LOW Severity Alerts: {results['low_alerts']}\n")
    
#     # Expected behavior assessment
#     if expected_threat_level == "NORMAL":
#         if results['high_alerts'] == 0 and detection_rate < 20:
#             print(Fore.GREEN + "✓ PASS: System correctly identified normal behavior")
#         else:
#             print(Fore.RED + "✗ FAIL: Too many false positives on normal data")
    
#     elif expected_threat_level == "SUSPICIOUS":
#         if detection_rate >= 60 and results['medium_alerts'] + results['high_alerts'] > 0:
#             print(Fore.GREEN + "✓ PASS: System detected suspicious activities")
#         else:
#             print(Fore.RED + "✗ FAIL: Missed suspicious activities")
    
#     elif expected_threat_level == "MALICIOUS":
#         if detection_rate >= 80 and results['high_alerts'] >= total * 0.6:
#             print(Fore.GREEN + "✓ PASS: System detected malicious threats effectively")
#         else:
#             print(Fore.RED + "✗ FAIL: Failed to identify clear threats")
    
#     print()


# def main():
#     print(Fore.CYAN + Style.BRIGHT + "\n" + "="*80)
#     print(Fore.CYAN + Style.BRIGHT + " "*20 + "SYSTEM EVALUATION REPORT")
#     print(Fore.CYAN + Style.BRIGHT + "="*80)
    
#     # Test 1: Normal Behavior
#     normal_results = evaluate_category(
#         "Normal User Activity",
#         "test_data/normal",
#         "Should have minimal or no alerts"
#     )
#     calculate_metrics(normal_results, "NORMAL")
    
#     # Test 2: Suspicious Behavior
#     suspicious_results = evaluate_category(
#         "Suspicious Activity",
#         "test_data/suspicious",
#         "Should detect most with MEDIUM/HIGH severity"
#     )
#     calculate_metrics(suspicious_results, "SUSPICIOUS")
    
#     # Test 3: Malicious Behavior
#     malicious_results = evaluate_category(
#         "Malicious Insider Threats",
#         "test_data/malicious",
#         "Should detect all with HIGH severity"
#     )
#     calculate_metrics(malicious_results, "MALICIOUS")
    
#     # Overall System Performance
#     print(Fore.CYAN + Style.BRIGHT + "\n" + "="*80)
#     print(Fore.CYAN + Style.BRIGHT + " "*25 + "OVERALL ASSESSMENT")
#     print(Fore.CYAN + Style.BRIGHT + "="*80 + "\n")
    
#     total_tested = (normal_results['total_logs'] + 
#                    suspicious_results['total_logs'] + 
#                    malicious_results['total_logs'])
    
#     total_detected = (normal_results['detected'] + 
#                      suspicious_results['detected'] + 
#                      malicious_results['detected'])
    
#     overall_detection = (total_detected / total_tested * 100) if total_tested > 0 else 0
    
#     print(Fore.WHITE + f"Total Test Cases: {total_tested}")
#     print(Fore.GREEN + f"Overall Detection Rate: {overall_detection:.1f}%")
    
#     # False Positive Rate (alerts on normal data)
#     false_positive_rate = (normal_results['detected'] / normal_results['total_logs'] * 100) if normal_results['total_logs'] > 0 else 0
#     print(Fore.YELLOW + f"False Positive Rate: {false_positive_rate:.1f}%")
    
#     # True Positive Rate (detection of actual threats)
#     actual_threats = suspicious_results['total_logs'] + malicious_results['total_logs']
#     detected_threats = suspicious_results['detected'] + malicious_results['detected']
#     true_positive_rate = (detected_threats / actual_threats * 100) if actual_threats > 0 else 0
#     print(Fore.GREEN + f"True Positive Rate: {true_positive_rate:.1f}%\n")
    
#     # Final Grade
#     if true_positive_rate >= 80 and false_positive_rate <= 30:
#         print(Fore.GREEN + Style.BRIGHT + "🎉 EXCELLENT: System performs well!")
#     elif true_positive_rate >= 60 and false_positive_rate <= 50:
#         print(Fore.YELLOW + Style.BRIGHT + "⚠ GOOD: System needs minor tuning")
#     else:
#         print(Fore.RED + Style.BRIGHT + "❌ POOR: System needs significant improvements")
    
#     print()


# if __name__ == "__main__":
#     main()

#----------------------------------------------------------------------------------------------------------
# evaluate_system.py (THESIS-FRIENDLY)
# - Prints clean, thesis-ready metrics + per-log-type breakdown
# - Computes: Accuracy, Precision, Recall/TPR, FPR, F1
# - Uses your existing detector functions: scan_email, scan_file, scan_logon
# - Assumes: normal=ground truth "no threat", suspicious+malicious="threat"

import os
import pandas as pd
from detector import scan_email, scan_file, scan_logon

# ---------------- CONFIG ----------------
CATEGORIES = [
    ("Normal User Activity",   "test_data/normal",     0),  # ground truth = 0 (normal)
    ("Suspicious Activity",    "test_data/suspicious", 1),  # ground truth = 1 (threat)
    ("Malicious Insider Threats","test_data/malicious", 1), # ground truth = 1 (threat)
]
LOG_TYPES = ["email.csv", "file.csv", "logon.csv"]

THESIS_TITLE = "SYSTEM EVALUATION RESULTS (THESIS METRICS)"
PRINT_SAMPLES_PER_CATEGORY = 3  # show a few alerts as evidence


# ---------------- HELPERS ----------------
def safe_read_csv(path: str) -> pd.DataFrame:
    return pd.read_csv(path) if os.path.exists(path) else pd.DataFrame()

def scan_by_type(log_type: str, path: str) -> pd.DataFrame:
    if log_type == "email.csv":
        return scan_email(path)
    if log_type == "file.csv":
        return scan_file(path)
    if log_type == "logon.csv":
        return scan_logon(path)
    return pd.DataFrame()

def confusion_metrics(tp, fp, tn, fn):
    total = tp + fp + tn + fn
    accuracy  = (tp + tn) / total if total else 0.0
    precision = tp / (tp + fp) if (tp + fp) else 0.0
    recall    = tp / (tp + fn) if (tp + fn) else 0.0  # TPR
    fpr       = fp / (fp + tn) if (fp + tn) else 0.0
    f1        = (2 * precision * recall) / (precision + recall) if (precision + recall) else 0.0
    return {
        "total": total,
        "accuracy": accuracy,
        "precision": precision,
        "recall_tpr": recall,
        "fpr": fpr,
        "f1": f1
    }

def format_pct(x: float) -> str:
    return f"{x*100:.1f}%"

def summarize_alerts(df_results: pd.DataFrame):
    if df_results.empty:
        return {"HIGH": 0, "MEDIUM": 0, "LOW": 0}
    return {
        "HIGH": int((df_results["severity"] == "HIGH").sum()),
        "MEDIUM": int((df_results["severity"] == "MEDIUM").sum()),
        "LOW": int((df_results["severity"] == "LOW").sum()),
    }


# ---------------- CORE EVAL ----------------
def evaluate():
    print("\n" + "=" * 90)
    print(f"{THESIS_TITLE:^90}")
    print("=" * 90)

    # Collect per-category and per-log-type stats
    per_category_rows = []
    per_logtype_rows = []

    # Global confusion (normal vs threat)
    global_tp = global_fp = global_tn = global_fn = 0

    # Per-log-type confusion (normal vs threat)
    log_conf = {lt: {"tp":0,"fp":0,"tn":0,"fn":0} for lt in LOG_TYPES}

    for cat_name, folder, y_true in CATEGORIES:
        cat_total = 0
        cat_detected = 0
        cat_high = cat_med = cat_low = 0

        # category-level confusion (normal vs threat)
        cat_tp = cat_fp = cat_tn = cat_fn = 0

        evidence_samples = []

        for lt in LOG_TYPES:
            path = os.path.join(folder, lt)
            if not os.path.exists(path):
                continue

            df_input = safe_read_csv(path)
            n = len(df_input)
            cat_total += n

            df_out = scan_by_type(lt, path)
            detected = len(df_out)
            cat_detected += detected

            sev = summarize_alerts(df_out)
            cat_high += sev["HIGH"]
            cat_med  += sev["MEDIUM"]
            cat_low  += sev["LOW"]

            # --- Convert "detected alerts" to predicted label ---
            # If a row produced an alert -> predicted threat (1) else normal (0)
            # We don't have per-row matching IDs, so we treat counts:
            # - For normal category (y_true=0): alerts are FP; non-alerts are TN
            # - For threat categories (y_true=1): alerts are TP; non-alerts are FN
            if y_true == 0:
                fp = detected
                tn = n - detected
                tp = fn = 0
            else:
                tp = detected
                fn = n - detected
                fp = tn = 0

            # accumulate per-category confusion
            cat_tp += tp; cat_fp += fp; cat_tn += tn; cat_fn += fn

            # accumulate global confusion
            global_tp += tp; global_fp += fp; global_tn += tn; global_fn += fn

            # accumulate per-log-type confusion
            log_conf[lt]["tp"] += tp
            log_conf[lt]["fp"] += fp
            log_conf[lt]["tn"] += tn
            log_conf[lt]["fn"] += fn

            # Collect small evidence samples for thesis (a few alerts only)
            if not df_out.empty and len(evidence_samples) < PRINT_SAMPLES_PER_CATEGORY:
                take = df_out.head(max(0, PRINT_SAMPLES_PER_CATEGORY - len(evidence_samples)))
                for _, r in take.iterrows():
                    evidence_samples.append({
                        "category": cat_name,
                        "log_type": lt.replace(".csv",""),
                        "user": r.get("user",""),
                        "severity": r.get("severity",""),
                        "risk": float(r.get("risk",0.0)),
                        "explanation": r.get("explanation","")
                    })

        # Category metrics
        m = confusion_metrics(cat_tp, cat_fp, cat_tn, cat_fn)
        per_category_rows.append({
            "Category": cat_name,
            "Total Events": cat_total,
            "Alerts": cat_detected,
            "Alert Rate": format_pct(cat_detected / cat_total) if cat_total else "0.0%",
            "HIGH": cat_high,
            "MEDIUM": cat_med,
            "LOW": cat_low,
            "Accuracy": format_pct(m["accuracy"]),
            "Precision": format_pct(m["precision"]),
            "Recall (TPR)": format_pct(m["recall_tpr"]),
            "FPR": format_pct(m["fpr"]),
            "F1": format_pct(m["f1"]),
        })

        # Print category section (thesis-friendly)
        print("\n" + "-" * 90)
        print(f"{cat_name}".upper())
        print("-" * 90)
        print(f"Dataset Folder: {folder}")
        print(f"Ground Truth Label: {'THREAT (1)' if y_true==1 else 'NORMAL (0)'}")
        print(f"Total Events: {cat_total} | Alerts: {cat_detected} | Alert Rate: {format_pct(cat_detected/cat_total) if cat_total else '0.0%'}")
        print(f"Severity Counts -> HIGH: {cat_high}, MEDIUM: {cat_med}, LOW: {cat_low}")
        print(f"Metrics -> Accuracy: {format_pct(m['accuracy'])}, Precision: {format_pct(m['precision'])}, "
              f"Recall/TPR: {format_pct(m['recall_tpr'])}, FPR: {format_pct(m['fpr'])}, F1: {format_pct(m['f1'])}")

        if evidence_samples:
            print("\nEvidence (sample alerts):")
            for e in evidence_samples:
                print(f" - [{e['log_type']}] User={e['user']} | Sev={e['severity']} | Risk={e['risk']:.2f} | {e['explanation']}")

    # Per-log-type table
    for lt in LOG_TYPES:
        tp = log_conf[lt]["tp"]; fp = log_conf[lt]["fp"]; tn = log_conf[lt]["tn"]; fn = log_conf[lt]["fn"]
        m = confusion_metrics(tp, fp, tn, fn)
        per_logtype_rows.append({
            "Log Type": lt.replace(".csv",""),
            "TP": tp, "FP": fp, "TN": tn, "FN": fn,
            "Accuracy": format_pct(m["accuracy"]),
            "Precision": format_pct(m["precision"]),
            "Recall (TPR)": format_pct(m["recall_tpr"]),
            "FPR": format_pct(m["fpr"]),
            "F1": format_pct(m["f1"]),
        })

    # Global summary
    gm = confusion_metrics(global_tp, global_fp, global_tn, global_fn)

    print("\n" + "=" * 90)
    print(f"{'OVERALL PERFORMANCE (NORMAL vs THREAT)':^90}")
    print("=" * 90)
    print(f"Confusion Matrix Counts: TP={global_tp}, FP={global_fp}, TN={global_tn}, FN={global_fn}")
    print(f"Accuracy: {format_pct(gm['accuracy'])} | Precision: {format_pct(gm['precision'])} | "
          f"Recall/TPR: {format_pct(gm['recall_tpr'])} | FPR: {format_pct(gm['fpr'])} | F1: {format_pct(gm['f1'])}")

    # Print thesis-ready tables
    print("\n" + "=" * 90)
    print(f"{'TABLE A: RESULTS BY TEST CATEGORY':^90}")
    print("=" * 90)
    print(pd.DataFrame(per_category_rows).to_string(index=False))

    print("\n" + "=" * 90)
    print(f"{'TABLE B: RESULTS BY LOG TYPE (EMAIL/FILE/LOGON)':^90}")
    print("=" * 90)
    print(pd.DataFrame(per_logtype_rows).to_string(index=False))

    # Optional: final verdict line (academic tone)
    print("\n" + "-" * 90)
    if gm["recall_tpr"] >= 0.80 and gm["fpr"] <= 0.30:
        verdict = "Overall results indicate strong threat detection capability with acceptable false positive levels for security monitoring."
    elif gm["recall_tpr"] >= 0.60:
        verdict = "System demonstrates moderate performance; further threshold tuning and rule calibration can reduce false positives."
    else:
        verdict = "System performance requires improvement; consider revising feature engineering, thresholds, and model selection."
    print("Conclusion:", verdict)
    print("-" * 90 + "\n")


if __name__ == "__main__":
    evaluate()
