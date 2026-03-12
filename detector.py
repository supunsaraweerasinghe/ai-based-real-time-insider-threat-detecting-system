# # import os
# # import pandas as pd
# # import time
# # from mitigation import handle_mitigation
# # import time as t
# # import threading
# # from privacy import hash_user
# # from mapping_manager import store_mapping
# # LOGS_FOLDER = "logs"
# # REALTIME_FOLDER = "realtime_logs"


# # def is_unusual_hour(hour):
# #     return hour < 6 or hour > 22


# # # ---------------- EMAIL ----------------
# # def scan_email(path):
# #     df = pd.read_csv(path)
# #     results = []

# #     for _, row in df.iterrows():
# #         risk = 0.0
# #         reasons = []

# #         hour = pd.to_datetime(row["date"]).hour
# #         if is_unusual_hour(hour):
# #             risk += 0.06
# #             reasons.append("Email sent at night")

# #         if pd.notna(row["attachments"]) and row["attachments"] != "":
# #             risk += 0.06
# #             reasons.append("Email contains attachment")

# #         if len(str(row["content"])) > 100:
# #             risk += 0.03
# #             reasons.append("Suspiciously long email content")

# #         if risk >= 0.12:
# #             severity = "HIGH"
# #         elif risk >= 0.06:
# #             severity = "MEDIUM"
# #         else:
# #             continue

# #         action = handle_mitigation(row["user"], severity, risk, "; ".join(reasons))

# #         results.append({
# #             "user": row["user"],
# #             "severity": severity,
# #             "risk": risk,
# #             "explanation": "; ".join(reasons),
# #             "action": action
# #         })

# #     return pd.DataFrame(results)


# # # ---------------- FILE ----------------
# # def scan_file(path):
# #     df = pd.read_csv(path)
# #     results = []

# #     for _, row in df.iterrows():
# #         risk = 0.0
# #         reasons = []

# #         if row["size"] > 1024 * 1024:
# #             risk += 0.04
# #             reasons.append("Large file accessed")

# #         hour = pd.to_datetime(row["date"]).hour
# #         if is_unusual_hour(hour):
# #             risk += 0.04
# #             reasons.append("File accessed at unusual hour")

# #         if row["filename"].lower().endswith(".exe"):
# #             risk += 0.04
# #             reasons.append("Executable file accessed")

# #         if risk >= 0.08:
# #             severity = "HIGH"
# #         elif risk >= 0.04:
# #             severity = "MEDIUM"
# #         else:
# #             continue

# #         action = handle_mitigation(row["user"], severity, risk, "; ".join(reasons))

# #         results.append({
# #             "user": row["user"],
# #             "severity": severity,
# #             "risk": risk,
# #             "explanation": "; ".join(reasons),
# #             "action": action
# #         })

# #     return pd.DataFrame(results)


# # # ---------------- LOGON ----------------
# # def scan_logon(path):
# #     df = pd.read_csv(path)
# #     results = []

# #     for _, row in df.iterrows():
# #         if is_unusual_hour(row["hour"]):
# #             risk = 0.07
# #             severity = "MEDIUM"
# #             reason = "Login at unusual hour"

# #             action = handle_mitigation(row["user"], severity, risk, reason)

# #             results.append({
# #                 "user": row["user"],
# #                 "severity": severity,
# #                 "risk": risk,
# #                 "explanation": reason,
# #                 "action": action
# #             })

# #     return pd.DataFrame(results)


# # # ---------------- EXISTING FILES ----------------
# # def scan_existing_files():
# #     all_results = []

# #     for file in os.listdir(LOGS_FOLDER):
# #         path = os.path.join(LOGS_FOLDER, file)

# #         if file == "email.csv":
# #             all_results.append(scan_email(path))
# #         elif file == "file.csv":
# #             all_results.append(scan_file(path))
# #         elif file == "logon.csv":
# #             all_results.append(scan_logon(path))

# #     if all_results:
# #         return pd.concat(all_results, ignore_index=True)

# #     return pd.DataFrame()


# # # ---------------- REALTIME ----------------
# # def real_time_monitoring():

# #     print(f"[INFO] Real-time monitoring started on folder: {REALTIME_FOLDER}")
# #     print("[INFO] Press ENTER to stop monitoring...\n")

# #     seen_files = set(os.listdir(REALTIME_FOLDER))

# #     # Thread to wait for Enter key
# #     stop_monitoring = False
# #     def wait_for_enter():
# #         nonlocal stop_monitoring
# #         input()
# #         stop_monitoring = True

# #     threading.Thread(target=wait_for_enter, daemon=True).start()

# #     while not stop_monitoring:
# #         current_files = {f for f in os.listdir(REALTIME_FOLDER) if f.endswith(".csv")}
# #         new_files = current_files - seen_files

# #         for file in new_files:
# #             path = os.path.join(REALTIME_FOLDER, file)

# #             # Wait until file is fully written
# #             last_size = -1
# #             while True:
# #                 size = os.path.getsize(path)
# #                 if size == last_size:
# #                     break
# #                 last_size = size
# #                 t.sleep(0.5)

# #             print(f"[NEW LOG DETECTED] {path}")

# #             if "email" in file.lower():
# #                 df = scan_email(path)
# #             elif "file" in file.lower():
# #                 df = scan_file(path)
# #             elif "logon" in file.lower():
# #                 df = scan_logon(path)
# #             else:
# #                 continue

# #             if not df.empty:
# #                 # Hash all users in the DataFrame
# #                 from mapping_manager import store_mapping
# #                 df['user'] = df['user'].apply(store_mapping)

# #                 # Print alerts with hashed usernames
# #                 for _, row in df.iterrows():
# #                     print(f"🚨 ALERT | User: {row['user']} | Severity: {row['severity']}")
# #                     print(f"Severity: {row['severity']} | Risk: {row['risk']:.2f}")
# #                     print(f"   Reason: {row['explanation']}")
# #                     print(f"   Action taken: {row['action']}\n")
# #             else:
# #                 print("[INFO] No anomalies detected.\n")

# #         seen_files = current_files
# #         t.sleep(1)

# #     print("\n[INFO] Monitoring stopped.")
# #.................................................................................................
# #works well  below one
# #------------------------------------------------------------------------------------------
# #DETECTION USING AI MODELS 
# #------------------------------------------------------------------------------------------
# # # detector.py - AI Model Version (Final Fixed)
# # import os
# # import pandas as pd
# # import time
# # import threading
# # import numpy as np
# # import joblib
# # import warnings
# # from mitigation import handle_mitigation
# # import time as t
# # from mapping_manager import store_mapping

# # # Suppress warnings
# # warnings.filterwarnings('ignore')

# # LOGS_FOLDER = "logs"
# # REALTIME_FOLDER = "realtime_logs"

# # # Load trained AI models
# # print("[INFO] Loading AI models...")
# # try:
# #     EMAIL_MODEL = joblib.load("models/email_model.pkl")
# #     FILE_MODEL = joblib.load("models/file_model.pkl")
# #     LOGON_MODEL = joblib.load("models/login_model.pkl")
# #     print("[INFO] ✓ All AI models loaded successfully\n")
# # except Exception as e:
# #     print(f"[ERROR] Failed to load models: {e}")
# #     raise

# # # Risk thresholds for severity classification
# # THRESHOLDS = {
# #     "HIGH": 0.60,     # Only truly dangerous activities
# #     "MEDIUM": 0.50,   # Moderately suspicious
# #     "LOW": 0.40       # Slightly unusual
# # }


# # def is_unusual_hour(hour):
# #     """Check if hour is unusual (night time)"""
# #     return hour < 6 or hour > 22


# # def safe_encode_column(series, default_value=0):
# #     """Safely encode categorical column to numeric"""
# #     try:
# #         unique_values = series.unique()
# #         mapping = {val: idx for idx, val in enumerate(unique_values)}
# #         return series.map(mapping)
# #     except:
# #         return pd.Series([default_value] * len(series))


# # def preprocess_email_data(df):
# #     """Prepare email data for AI model prediction"""
# #     df = df.copy()
    
# #     # Extract hour from date
# #     df['hour'] = pd.to_datetime(df['date'], errors='coerce').dt.hour
# #     df['hour'] = df['hour'].fillna(12)
    
# #     # Create is_night flag
# #     df['is_night'] = df['hour'].apply(lambda h: 1 if is_unusual_hour(h) else 0)
    
# #     # Encode categorical features
# #     df['user_enc'] = safe_encode_column(df['user'])
# #     df['pc_enc'] = safe_encode_column(df['pc'])
# #     df['to_enc'] = safe_encode_column(df['to'])
    
# #     # Calculate email features
# #     df['content_length'] = df['content'].astype(str).str.len()
# #     df['has_attachment'] = df['attachments'].astype(int)
    
# #     # Ensure size column exists
# #     if 'size' not in df.columns:
# #         df['size'] = df['content_length']
    
# #     return df


# # def preprocess_file_data(df):
# #     """Prepare file data for AI model prediction"""
# #     df = df.copy()
    
# #     # Extract hour from date
# #     df['hour'] = pd.to_datetime(df['date'], errors='coerce').dt.hour
# #     df['hour'] = df['hour'].fillna(12)
    
# #     # Create is_night flag
# #     df['is_night'] = df['hour'].apply(lambda h: 1 if is_unusual_hour(h) else 0)
    
# #     # Encode categorical features
# #     df['user_enc'] = safe_encode_column(df['user'])
# #     df['pc_enc'] = safe_encode_column(df['pc'])
# #     df['file_enc'] = safe_encode_column(df['filename'])
    
# #     # File size as content_size
# #     df['content_size'] = df['size']
    
# #     return df


# # def preprocess_logon_data(df):
# #     """Prepare logon data for AI model prediction"""
# #     df = df.copy()
    
# #     # Create is_night flag
# #     df['is_night'] = df['hour'].apply(lambda h: 1 if is_unusual_hour(h) else 0)
    
# #     # Encode categorical features
# #     df['user_enc'] = safe_encode_column(df['user'])
# #     df['pc_enc'] = safe_encode_column(df['pc'])
    
# #     return df


# # # def get_isolation_forest_score(model, features):
# # #     """
# # #     Convert IsolationForest output to normalized risk score (0-1 range)
# # #     Higher score = more anomalous = higher risk
# # #     """
# # #     try:
# # #         # Get anomaly scores using decision_function
# # #         # More negative = more anomalous
# # #         anomaly_score = model.decision_function(features)[0]
        
# # #         # Normalize to 0-1 range
# # #         # IsolationForest typically returns scores between -0.5 and 0.5
# # #         # We want: more negative → higher risk
# # #         risk_score = 0.5 - anomaly_score  # Invert and shift
        
# # #         # Clip to reasonable range
# # #         risk_score = max(0.0, min(1.0, risk_score))
        
# # #         return float(risk_score)
        
# # #     except AttributeError:
# # #         # Fallback if decision_function doesn't exist
# # #         prediction = model.predict(features)[0]
# # #         return 0.75 if prediction == -1 else 0.25

# # def get_isolation_forest_score(model, features):
# #     """
# #     Convert IsolationForest output to normalized risk score (0-1 range)
# #     Enhanced to create better separation between normal and anomalous
# #     """
# #     try:
# #         # Get anomaly scores using decision_function
# #         anomaly_score = model.decision_function(features)[0]
        
# #         # Enhanced normalization with better spread
# #         # IsolationForest typically returns scores between -0.5 and 0.5
# #         # We apply exponential scaling to amplify differences
        
# #         # Invert and shift: more negative = more anomalous
# #         base_score = 0.5 - anomaly_score
        
# #         # Apply exponential scaling to create better separation
# #         # This makes truly anomalous data stand out more
# #         risk_score = 1 / (1 + np.exp(-5 * (base_score - 0.5)))  # Sigmoid function
        
# #         # Clip to 0-1 range
# #         risk_score = max(0.0, min(1.0, risk_score))
        
# #         return float(risk_score)
        
# #     except AttributeError:
# #         # Fallback if decision_function doesn't exist
# #         prediction = model.predict(features)[0]
# #         return 0.80 if prediction == -1 else 0.20

# # def get_severity_from_risk(risk_score):
# #     """Convert AI risk score to severity level"""
# #     if risk_score >= THRESHOLDS["HIGH"]:
# #         return "HIGH"
# #     elif risk_score >= THRESHOLDS["MEDIUM"]:
# #         return "MEDIUM"
# #     elif risk_score >= THRESHOLDS["LOW"]:
# #         return "LOW"
# #     else:
# #         return None


# # def generate_explanation(risk_score, data_type, row):
# #     """Generate human-readable explanation for the alert"""
# #     reasons = []
    
# #     # Add AI detection info
# #     reasons.append(f"AI detected anomaly (risk: {risk_score:.2f})")
    
# #     # Add contextual reasons based on data type
# #     if data_type == 'email':
# #         if row.get('is_night', 0) == 1:
# #             reasons.append("Email sent at night")
# #         if row.get('has_attachment', 0) == 1:
# #             reasons.append("Email contains attachment")
# #         if row.get('content_length', 0) > 500:
# #             reasons.append("Suspiciously long email content")
    
# #     elif data_type == 'file':
# #         if row.get('content_size', 0) > 1024 * 1024:
# #             reasons.append("Large file accessed")
# #         if row.get('is_night', 0) == 1:
# #             reasons.append("File accessed at unusual hour")
# #         if 'filename' in row and str(row['filename']).lower().endswith('.exe'):
# #             reasons.append("Executable file accessed")
    
# #     elif data_type == 'logon':
# #         if row.get('is_night', 0) == 1:
# #             reasons.append("Login at unusual hour")
    
# #     return "; ".join(reasons)


# # # ---------------- EMAIL SCANNER ----------------
# # def scan_email(path):
# #     """Scan email logs using AI model"""
# #     try:
# #         df = pd.read_csv(path)
# #         df = preprocess_email_data(df)
# #         results = []

# #         for idx, row in df.iterrows():
# #             try:
# #                 # Extract features: [user_enc, pc_enc, to_enc, size, content_length, has_attachment, hour, is_night]
# #                 features = [[
# #                     row['user_enc'],
# #                     row['pc_enc'],
# #                     row['to_enc'],
# #                     row['size'],
# #                     row['content_length'],
# #                     row['has_attachment'],
# #                     row['hour'],
# #                     row['is_night']
# #                 ]]
                
# #                 # Get AI model prediction
# #                 risk_score = get_isolation_forest_score(EMAIL_MODEL, np.array(features))
                
# #                 # Determine severity level
# #                 severity = get_severity_from_risk(risk_score)
# #                 if severity is None:
# #                     continue
                
# #                 # Generate explanation
# #                 explanation = generate_explanation(risk_score, 'email', row)
                
# #                 # Handle mitigation
# #                 action = handle_mitigation(row["user"], severity, risk_score, explanation)

# #                 results.append({
# #                     "user": row["user"],
# #                     "severity": severity,
# #                     "risk": risk_score,
# #                     "explanation": explanation,
# #                     "action": action
# #                 })
                
# #             except Exception as e:
# #                 print(f"[WARNING] Error processing email row {idx}: {e}")
# #                 continue

# #         return pd.DataFrame(results)
    
# #     except Exception as e:
# #         print(f"[ERROR] Failed to scan email file: {e}")
# #         return pd.DataFrame()


# # # ---------------- FILE SCANNER ----------------
# # def scan_file(path):
# #     """Scan file logs using AI model"""
# #     try:
# #         df = pd.read_csv(path)
# #         df = preprocess_file_data(df)
# #         results = []

# #         for idx, row in df.iterrows():
# #             try:
# #                 # Extract features: [user_enc, file_enc, pc_enc, content_size, hour, is_night]
# #                 features = [[
# #                     row['user_enc'],
# #                     row['file_enc'],
# #                     row['pc_enc'],
# #                     row['content_size'],
# #                     row['hour'],
# #                     row['is_night']
# #                 ]]
                
# #                 # Get AI model prediction
# #                 risk_score = get_isolation_forest_score(FILE_MODEL, np.array(features))
                
# #                 # Determine severity level
# #                 severity = get_severity_from_risk(risk_score)
# #                 if severity is None:
# #                     continue
                
# #                 # Generate explanation
# #                 explanation = generate_explanation(risk_score, 'file', row)
                
# #                 # Handle mitigation
# #                 action = handle_mitigation(row["user"], severity, risk_score, explanation)

# #                 results.append({
# #                     "user": row["user"],
# #                     "severity": severity,
# #                     "risk": risk_score,
# #                     "explanation": explanation,
# #                     "action": action
# #                 })
                
# #             except Exception as e:
# #                 print(f"[WARNING] Error processing file row {idx}: {e}")
# #                 continue

# #         return pd.DataFrame(results)
    
# #     except Exception as e:
# #         print(f"[ERROR] Failed to scan file: {e}")
# #         return pd.DataFrame()


# # # ---------------- LOGON SCANNER ----------------
# # def scan_logon(path):
# #     """Scan logon logs using AI model"""
# #     try:
# #         df = pd.read_csv(path)
# #         df = preprocess_logon_data(df)
# #         results = []

# #         for idx, row in df.iterrows():
# #             try:
# #                 # Extract features: [user_enc, pc_enc, hour] - ONLY 3 features
# #                 features = [[
# #                     row['user_enc'],
# #                     row['pc_enc'],
# #                     row['hour']
# #                 ]]
                
# #                 # Get AI model prediction
# #                 risk_score = get_isolation_forest_score(LOGON_MODEL, np.array(features))
                
# #                 # Determine severity level
# #                 severity = get_severity_from_risk(risk_score)
# #                 if severity is None:
# #                     continue
                
# #                 # Generate explanation
# #                 explanation = generate_explanation(risk_score, 'logon', row)
                
# #                 # Handle mitigation
# #                 action = handle_mitigation(row["user"], severity, risk_score, explanation)

# #                 results.append({
# #                     "user": row["user"],
# #                     "severity": severity,
# #                     "risk": risk_score,
# #                     "explanation": explanation,
# #                     "action": action
# #                 })
                
# #             except Exception as e:
# #                 print(f"[WARNING] Error processing logon row {idx}: {e}")
# #                 continue

# #         return pd.DataFrame(results)
    
# #     except Exception as e:
# #         print(f"[ERROR] Failed to scan logon file: {e}")
# #         return pd.DataFrame()


# # # ---------------- EXISTING FILES SCANNER ----------------
# # def scan_existing_files():
# #     """Scan all existing log files in logs/ folder"""
# #     all_results = []

# #     if not os.path.exists(LOGS_FOLDER):
# #         print(f"[WARNING] Logs folder not found: {LOGS_FOLDER}")
# #         return pd.DataFrame()

# #     for file in os.listdir(LOGS_FOLDER):
# #         path = os.path.join(LOGS_FOLDER, file)

# #         if file == "email.csv":
# #             all_results.append(scan_email(path))
# #         elif file == "file.csv":
# #             all_results.append(scan_file(path))
# #         elif file == "logon.csv":
# #             all_results.append(scan_logon(path))

# #     if all_results:
# #         return pd.concat(all_results, ignore_index=True)

# #     return pd.DataFrame()


# # # # ---------------- REALTIME MONITORING ----------------
# # # def real_time_monitoring():
# # #     """Monitor realtime_logs/ folder for new CSV files"""
# # #     if not os.path.exists(REALTIME_FOLDER):
# # #         print(f"[ERROR] Realtime folder not found: {REALTIME_FOLDER}")
# # #         return
    
# # #     print(f"[INFO] Real-time monitoring started on folder: {REALTIME_FOLDER}")
# # #     print("[INFO] Press ENTER to stop monitoring...\n")

# # #     seen_files = set(os.listdir(REALTIME_FOLDER))

# # #     # Thread to wait for Enter key
# # #     stop_monitoring = False
# # #     def wait_for_enter():
# # #         nonlocal stop_monitoring
# # #         input()
# # #         stop_monitoring = True

# # #     threading.Thread(target=wait_for_enter, daemon=True).start()

# # #     while not stop_monitoring:
# # #         current_files = {f for f in os.listdir(REALTIME_FOLDER) if f.endswith(".csv")}
# # #         new_files = current_files - seen_files

# # #         for file in new_files:
# # #             path = os.path.join(REALTIME_FOLDER, file)

# # #             # Wait until file is fully written
# # #             last_size = -1
# # #             while True:
# # #                 try:
# # #                     size = os.path.getsize(path)
# # #                     if size == last_size:
# # #                         break
# # #                     last_size = size
# # #                     t.sleep(0.5)
# # #                 except:
# # #                     break

# # #             print(f"[NEW LOG DETECTED] {path}")

# # #             # Scan based on file type
# # #             if "email" in file.lower():
# # #                 df = scan_email(path)
# # #             elif "file" in file.lower():
# # #                 df = scan_file(path)
# # #             elif "logon" in file.lower():
# # #                 df = scan_logon(path)
# # #             else:
# # #                 continue

# # #             if not df.empty:
# # #                 # Hash all users in the DataFrame for privacy
# # #                 df['user'] = df['user'].apply(store_mapping)

# # #                 # Print alerts with hashed usernames
# # #                 for _, row in df.iterrows():
# # #                     print(f"🚨 ALERT | User: {row['user']} | Severity: {row['severity']}")
# # #                     print(f"Severity: {row['severity']} | Risk: {row['risk']:.2f}")
# # #                     print(f"   Reason: {row['explanation']}")
# # #                     print(f"   Action taken: {row['action']}\n")
# # #             else:
# # #                 print("[INFO] No anomalies detected.\n")

# # #         seen_files = current_files
# # #         t.sleep(1)

# # #     print("\n[INFO] Monitoring stopped.")

# # # ---------------- REALTIME MONITORING ----------------
# # def real_time_monitoring():
# #     """Monitor realtime_logs/ folder for new CSV files"""
# #     if not os.path.exists(REALTIME_FOLDER):
# #         print(f"[ERROR] Realtime folder not found: {REALTIME_FOLDER}")
# #         return
    
# #     print(f"[INFO] Real-time monitoring started on folder: {REALTIME_FOLDER}")
# #     print("[INFO] Press ENTER to stop monitoring...\n")

# #     seen_files = set(os.listdir(REALTIME_FOLDER))

# #     # Thread to wait for Enter key
# #     stop_monitoring = False
# #     def wait_for_enter():
# #         nonlocal stop_monitoring
# #         input()
# #         stop_monitoring = True

# #     threading.Thread(target=wait_for_enter, daemon=True).start()

# #     while not stop_monitoring:
# #         current_files = {f for f in os.listdir(REALTIME_FOLDER) if f.endswith(".csv")}
# #         new_files = current_files - seen_files

# #         for file in new_files:
# #             path = os.path.join(REALTIME_FOLDER, file)

# #             # Wait until file is fully written
# #             last_size = -1
# #             while True:
# #                 try:
# #                     size = os.path.getsize(path)
# #                     if size == last_size:
# #                         break
# #                     last_size = size
# #                     t.sleep(0.5)
# #                 except:
# #                     break

# #             # Color codes
# #             cyan = '\033[96m'
# #             yellow = '\033[93m'
# #             reset = '\033[0m'
            
# #             print(f"{cyan}[NEW LOG DETECTED]{reset} {yellow}{path}{reset}")

# #             # Scan based on file type
# #             if "email" in file.lower():
# #                 df = scan_email(path)
# #             elif "file" in file.lower():
# #                 df = scan_file(path)
# #             elif "logon" in file.lower():
# #                 df = scan_logon(path)
# #             else:
# #                 continue

# #             if not df.empty:
# #                 # Hash all users in the DataFrame for privacy
# #                 df['user'] = df['user'].apply(store_mapping)

# #                 # Print alerts with hashed usernames and colors
# #                 for _, row in df.iterrows():
# #                     # Determine color based on severity
# #                     if row['severity'] == 'HIGH':
# #                         severity_color = '\033[91m'  # Bright Red
# #                         emoji = '🔴'
# #                     elif row['severity'] == 'MEDIUM':
# #                         severity_color = '\033[93m'  # Bright Yellow
# #                         emoji = '🟡'
# #                     else:
# #                         severity_color = '\033[92m'  # Bright Green
# #                         emoji = '🟢'
                    
# #                     reset_color = '\033[0m'
# #                     cyan = '\033[96m'
# #                     white = '\033[97m'
# #                     green = '\033[92m'
# #                     red = '\033[91m'
                    
# #                     print(f"{severity_color}{emoji} ALERT | User: {white}{row['user']}{severity_color} | Severity: {row['severity']}{reset_color}")
# #                     print(f"{cyan}   Risk Score: {white}{row['risk']:.2f}{reset_color}")
# #                     print(f"{cyan}   Reason: {white}{row['explanation']}{reset_color}")
# #                     print(f"{cyan}   Action taken: {green if row['action'] == 'Logged' else red}{row['action']}{reset_color}\n")
# #             else:
# #                 green = '\033[92m'
# #                 reset = '\033[0m'
# #                 print(f"{green}[INFO] No anomalies detected.{reset}\n")

# #         seen_files = current_files
# #         t.sleep(1)

# #     print("\n[INFO] Monitoring stopped.")

# #................................................................................................

# # detector.py - AI Model Version (FULLY OPTIMIZED)
# import os
# import pandas as pd
# import time
# import threading
# import numpy as np
# import joblib
# import warnings
# from mitigation import handle_mitigation
# import time as t
# from mapping_manager import store_mapping

# # Suppress warnings
# warnings.filterwarnings('ignore')

# LOGS_FOLDER = "logs"
# REALTIME_FOLDER = "realtime_logs"

# # Load trained AI models
# print("[INFO] Loading AI models...")
# try:
#     EMAIL_MODEL = joblib.load("models/email_model.pkl")
#     FILE_MODEL = joblib.load("models/file_model.pkl")
#     LOGON_MODEL = joblib.load("models/logon_model.pkl")
#     print("[INFO] ✓ All AI models loaded successfully\n")
# except Exception as e:
#     print(f"[ERROR] Failed to load models: {e}")
#     raise

# # Risk thresholds for severity classification
# THRESHOLDS = {
#     "HIGH": 0.70,     # Top tier threats
#     "MEDIUM": 0.55,   # Moderate threats
#     "LOW": 0.40       # Minor anomalies
# }

# def is_unusual_hour(hour):
#     """Check if hour is unusual (night time)"""
#     return hour < 6 or hour > 22


# def safe_encode_column(series, default_value=0):
#     """Safely encode categorical column to numeric"""
#     try:
#         unique_values = series.unique()
#         mapping = {val: idx for idx, val in enumerate(unique_values)}
#         return series.map(mapping)
#     except:
#         return pd.Series([default_value] * len(series))


# def preprocess_email_data(df):
#     """Prepare email data for AI model prediction"""
#     df = df.copy()
    
#     # Extract hour from date
#     df['hour'] = pd.to_datetime(df['date'], errors='coerce').dt.hour
#     df['hour'] = df['hour'].fillna(12)
    
#     # Create is_night flag
#     df['is_night'] = df['hour'].apply(lambda h: 1 if is_unusual_hour(h) else 0)
    
#     # Encode categorical features
#     df['user_enc'] = safe_encode_column(df['user'])
#     df['pc_enc'] = safe_encode_column(df['pc'])
#     df['to_enc'] = safe_encode_column(df['to'])
    
#     # Calculate email features
#     df['content_length'] = df['content'].astype(str).str.len()
#     df['has_attachment'] = df['attachments'].astype(int)
    
#     # Ensure size column exists
#     if 'size' not in df.columns:
#         df['size'] = df['content_length']
    
#     return df


# def preprocess_file_data(df):
#     """Prepare file data for AI model prediction"""
#     df = df.copy()
    
#     # Extract hour from date
#     df['hour'] = pd.to_datetime(df['date'], errors='coerce').dt.hour
#     df['hour'] = df['hour'].fillna(12)
    
#     # Create is_night flag
#     df['is_night'] = df['hour'].apply(lambda h: 1 if is_unusual_hour(h) else 0)
    
#     # Encode categorical features
#     df['user_enc'] = safe_encode_column(df['user'])
#     df['pc_enc'] = safe_encode_column(df['pc'])
#     df['file_enc'] = safe_encode_column(df['filename'])
    
#     # File size as content_size
#     df['content_size'] = df['size']
    
#     return df


# def preprocess_logon_data(df):
#     """Prepare logon data for AI model prediction"""
#     df = df.copy()
    
#     # Create is_night flag
#     df['is_night'] = df['hour'].apply(lambda h: 1 if is_unusual_hour(h) else 0)
    
#     # Encode categorical features
#     df['user_enc'] = safe_encode_column(df['user'])
#     df['pc_enc'] = safe_encode_column(df['pc'])
    
#     return df


# def get_isolation_forest_score(model, features):
#     """Convert IsolationForest score with NEW models (contamination=0.10)"""
#     try:
#         anomaly_score = model.decision_function(features)[0]
        
#         # New calibration for contamination=0.10 models
#         # Normal: around 0.0, Suspicious: around -0.15, Malicious: around -0.25
        
#         if anomaly_score >= 0.0:
#             risk_score = 0.30  # Very normal
#         elif anomaly_score >= -0.10:
#             risk_score = 0.45  # Slightly unusual
#         elif anomaly_score >= -0.15:
#             risk_score = 0.60  # Suspicious
#         elif anomaly_score >= -0.20:
#             risk_score = 0.75  # Very suspicious
#         else:
#             risk_score = 0.90  # Highly malicious
        
#         return float(risk_score)
#     except:
#         prediction = model.predict(features)[0]
#         return 0.75 if prediction == -1 else 0.30

# def get_severity_from_risk(risk_score):
#     """Convert AI risk score to severity level"""
#     if risk_score >= THRESHOLDS["HIGH"]:
#         return "HIGH"
#     elif risk_score >= THRESHOLDS["MEDIUM"]:
#         return "MEDIUM"
#     elif risk_score >= THRESHOLDS["LOW"]:
#         return "LOW"
#     else:
#         return None


# def generate_explanation(risk_score, data_type, row):
#     """Generate human-readable explanation for the alert"""
#     reasons = []
    
#     # Add AI detection info
#     reasons.append(f"AI detected anomaly (risk: {risk_score:.2f})")
    
#     # Add contextual reasons based on data type
#     if data_type == 'email':
#         if row.get('is_night', 0) == 1:
#             reasons.append("Email sent at night")
#         if row.get('has_attachment', 0) == 1:
#             reasons.append("Email contains attachment")
#         if row.get('content_length', 0) > 500:
#             reasons.append("Suspiciously long email content")
    
#     elif data_type == 'file':
#         if row.get('content_size', 0) > 1024 * 1024:
#             reasons.append("Large file accessed")
#         if row.get('is_night', 0) == 1:
#             reasons.append("File accessed at unusual hour")
#         if 'filename' in row and str(row['filename']).lower().endswith('.exe'):
#             reasons.append("Executable file accessed")
    
#     elif data_type == 'logon':
#         if row.get('is_night', 0) == 1:
#             reasons.append("Login at unusual hour")
    
#     return "; ".join(reasons)


# # ---------------- EMAIL SCANNER (OPTIMIZED) ----------------
# def scan_email(path):
#     """Scan email logs using AI model - OPTIMIZED"""
#     try:
#         df = pd.read_csv(path)
#         df = preprocess_email_data(df)
#         results = []

#         for idx, row in df.iterrows():
#             try:
#                 # Extract features
#                 features = np.array([[
#                     row['user_enc'],
#                     row['pc_enc'],
#                     row['to_enc'],
#                     row['size'],
#                     row['content_length'],
#                     row['has_attachment'],
#                     row['hour'],
#                     row['is_night']
#                 ]])
                
#                 # Get AI model prediction
#                 risk_score = get_isolation_forest_score(EMAIL_MODEL, features)
                
#                 # Determine severity level
#                 severity = get_severity_from_risk(risk_score)
#                 if severity is None:
#                     continue
                
#                 # Generate explanation
#                 explanation = generate_explanation(risk_score, 'email', row)
                
#                 # Handle mitigation
#                 action = handle_mitigation(row["user"], severity, risk_score, explanation)

#                 results.append({
#                     "user": row["user"],
#                     "severity": severity,
#                     "risk": risk_score,
#                     "explanation": explanation,
#                     "action": action
#                 })
                
#             except Exception as e:
#                 continue

#         return pd.DataFrame(results)
    
#     except Exception as e:
#         print(f"[ERROR] Failed to scan email file: {e}")
#         return pd.DataFrame()


# # ---------------- FILE SCANNER ----------------
# def scan_file(path):
#     """Scan file logs using AI model"""
#     try:
#         df = pd.read_csv(path)
#         df = preprocess_file_data(df)
#         results = []

#         for idx, row in df.iterrows():
#             try:
#                 # Extract features
#                 features = np.array([[
#                     row['user_enc'],
#                     row['file_enc'],
#                     row['pc_enc'],
#                     row['content_size'],
#                     row['hour'],
#                     row['is_night']
#                 ]])
                
#                 # Get AI model prediction
#                 risk_score = get_isolation_forest_score(FILE_MODEL, features)
                
#                 # Determine severity level
#                 severity = get_severity_from_risk(risk_score)
#                 if severity is None:
#                     continue
                
#                 # Generate explanation
#                 explanation = generate_explanation(risk_score, 'file', row)
                
#                 # Handle mitigation
#                 action = handle_mitigation(row["user"], severity, risk_score, explanation)

#                 results.append({
#                     "user": row["user"],
#                     "severity": severity,
#                     "risk": risk_score,
#                     "explanation": explanation,
#                     "action": action
#                 })
                
#             except Exception as e:
#                 continue

#         return pd.DataFrame(results)
    
#     except Exception as e:
#         print(f"[ERROR] Failed to scan file: {e}")
#         return pd.DataFrame()


# # ---------------- LOGON SCANNER ----------------
# def scan_logon(path):
#     """Scan logon logs using AI model"""
#     try:
#         df = pd.read_csv(path)
#         df = preprocess_logon_data(df)
#         results = []

#         for idx, row in df.iterrows():
#             try:
#                 # Extract features: [user_enc, pc_enc, hour] - ONLY 3 features
#                 features = np.array([[
#                     row['user_enc'],
#                     row['pc_enc'],
#                     row['hour']
#                 ]])
                
#                 # Get AI model prediction
#                 risk_score = get_isolation_forest_score(LOGON_MODEL, features)
                
#                 # Determine severity level
#                 severity = get_severity_from_risk(risk_score)
#                 if severity is None:
#                     continue
                
#                 # Generate explanation
#                 explanation = generate_explanation(risk_score, 'logon', row)
                
#                 # Handle mitigation
#                 action = handle_mitigation(row["user"], severity, risk_score, explanation)

#                 results.append({
#                     "user": row["user"],
#                     "severity": severity,
#                     "risk": risk_score,
#                     "explanation": explanation,
#                     "action": action
#                 })
                
#             except Exception as e:
#                 continue

#         return pd.DataFrame(results)
    
#     except Exception as e:
#         print(f"[ERROR] Failed to scan logon file: {e}")
#         return pd.DataFrame()


# # ---------------- EXISTING FILES SCANNER ----------------
# def scan_existing_files():
#     """Scan all existing log files in logs/ folder"""
#     all_results = []

#     if not os.path.exists(LOGS_FOLDER):
#         print(f"[WARNING] Logs folder not found: {LOGS_FOLDER}")
#         return pd.DataFrame()

#     for file in os.listdir(LOGS_FOLDER):
#         path = os.path.join(LOGS_FOLDER, file)

#         if file == "email.csv":
#             all_results.append(scan_email(path))
#         elif file == "file.csv":
#             all_results.append(scan_file(path))
#         elif file == "logon.csv":
#             all_results.append(scan_logon(path))

#     if all_results:
#         return pd.concat(all_results, ignore_index=True)

#     return pd.DataFrame()


# # ---------------- REALTIME MONITORING ----------------
# def real_time_monitoring():
#     """Monitor realtime_logs/ folder for new CSV files"""
#     if not os.path.exists(REALTIME_FOLDER):
#         print(f"[ERROR] Realtime folder not found: {REALTIME_FOLDER}")
#         return
    
#     print(f"[INFO] Real-time monitoring started on folder: {REALTIME_FOLDER}")
#     print("[INFO] Press ENTER to stop monitoring...\n")

#     seen_files = set(os.listdir(REALTIME_FOLDER))

#     # Thread to wait for Enter key
#     stop_monitoring = False
#     def wait_for_enter():
#         nonlocal stop_monitoring
#         input()
#         stop_monitoring = True

#     threading.Thread(target=wait_for_enter, daemon=True).start()

#     while not stop_monitoring:
#         current_files = {f for f in os.listdir(REALTIME_FOLDER) if f.endswith(".csv")}
#         new_files = current_files - seen_files

#         for file in new_files:
#             path = os.path.join(REALTIME_FOLDER, file)

#             # Wait until file is fully written
#             last_size = -1
#             while True:
#                 try:
#                     size = os.path.getsize(path)
#                     if size == last_size:
#                         break
#                     last_size = size
#                     t.sleep(0.5)
#                 except:
#                     break

#             # Color codes
#             cyan = '\033[96m'
#             yellow = '\033[93m'
#             reset = '\033[0m'
            
#             print(f"{cyan}[NEW LOG DETECTED]{reset} {yellow}{path}{reset}")

#             # Scan based on file type
#             if "email" in file.lower():
#                 df = scan_email(path)
#             elif "file" in file.lower():
#                 df = scan_file(path)
#             elif "logon" in file.lower():
#                 df = scan_logon(path)
#             else:
#                 continue

#             if not df.empty:
#                 # Hash all users in the DataFrame for privacy
#                 df['user'] = df['user'].apply(store_mapping)

#                 # Print alerts with hashed usernames and colors
#                 for _, row in df.iterrows():
#                     # Determine color based on severity
#                     if row['severity'] == 'HIGH':
#                         severity_color = '\033[91m'  # Bright Red
#                         emoji = '🔴'
#                     elif row['severity'] == 'MEDIUM':
#                         severity_color = '\033[93m'  # Bright Yellow
#                         emoji = '🟡'
#                     else:
#                         severity_color = '\033[92m'  # Bright Green
#                         emoji = '🟢'
                    
#                     reset_color = '\033[0m'
#                     cyan = '\033[96m'
#                     white = '\033[97m'
#                     green = '\033[92m'
#                     red = '\033[91m'
                    
#                     print(f"{severity_color}{emoji} ALERT | User: {white}{row['user']}{severity_color} | Severity: {row['severity']}{reset_color}")
#                     print(f"{cyan}   Risk Score: {white}{row['risk']:.2f}{reset_color}")
#                     print(f"{cyan}   Reason: {white}{row['explanation']}{reset_color}")
#                     print(f"{cyan}   Action taken: {green if row['action'] == 'Logged' else red}{row['action']}{reset_color}\n")
#             else:
#                 green = '\033[92m'
#                 reset = '\033[0m'
#                 print(f"{green}[INFO] No anomalies detected.{reset}\n")

#         seen_files = current_files
#         t.sleep(1)

#     print("\n[INFO] Monitoring stopped.")

#.................................................................................................

# # hybrid_detector.py - Combines AI with rule-based detection

#............................................................................works well
# import os
# import pandas as pd
# import time
# import threading
# import numpy as np
# import joblib
# import warnings
# from mitigation import handle_mitigation
# import time as t
# from mapping_manager import store_mapping

# warnings.filterwarnings('ignore')

# LOGS_FOLDER = "logs"
# REALTIME_FOLDER = "realtime_logs"

# # Load AI models
# print("[INFO] Loading AI models...")
# try:
#     EMAIL_MODEL = joblib.load("models/email_model.pkl")
#     FILE_MODEL = joblib.load("models/file_model.pkl")
#     LOGON_MODEL = joblib.load("models/logon_model.pkl")
#     print("[INFO] ✓ All AI models loaded successfully\n")
# except Exception as e:
#     print(f"[ERROR] Failed to load models: {e}")
#     raise

# # Severity thresholds
# THRESHOLDS = {
#     "HIGH": 0.62,
#     "MEDIUM": 0.50,
#     "LOW": 0.38
# }


# def is_unusual_hour(hour):
#     """Check if hour is unusual (night time)"""
#     return hour < 6 or hour > 22


# def safe_encode_column(series, default_value=0):
#     """Safely encode categorical column to numeric"""
#     try:
#         unique_values = series.unique()
#         mapping = {val: idx for idx, val in enumerate(unique_values)}
#         return series.map(mapping)
#     except:
#         return pd.Series([default_value] * len(series))


# def calculate_rule_based_score(data_type, row):
#     """
#     Calculate risk score using business rules
#     UPDATED: More aggressive scoring
#     """
#     rule_score = 0.0
    
#     if data_type == 'email':
#         # Night activity (strong indicator)
#         if row.get('is_night', 0) == 1:
#             rule_score += 0.25  # Increased from 0.15
        
#         # Large email
#         if row.get('size', 0) > 10000:
#             rule_score += 0.15  # Increased from 0.10
        
#         # Has attachment (common in data exfiltration)
#         if row.get('has_attachment', 0) == 1:
#             rule_score += 0.15  # Increased from 0.10
        
#         # Very long content
#         if row.get('content_length', 0) > 1000:
#             rule_score += 0.15  # Increased from 0.10
        
#         # External recipient (if we can detect it)
#         to_field = str(row.get('to', ''))
#         if 'gmail' in to_field or 'yahoo' in to_field or 'external' in to_field:
#             rule_score += 0.20
            
#     elif data_type == 'file':
#         # Night access (very suspicious)
#         if row.get('is_night', 0) == 1:
#             rule_score += 0.30  # Increased from 0.20
        
#         # Large file (>1MB) - potential data theft
#         if row.get('content_size', 0) > 1024 * 1024:
#             rule_score += 0.25  # Increased from 0.15
        
#         # Executable file (malware risk)
#         if 'filename' in row and str(row['filename']).lower().endswith('.exe'):
#             rule_score += 0.30  # Increased from 0.20
        
#         # Database files (.sql, .db)
#         if 'filename' in row:
#             fname = str(row['filename']).lower()
#             if fname.endswith(('.sql', '.db', '.mdb', '.accdb')):
#                 rule_score += 0.25
            
#     elif data_type == 'logon':
#         # Night login
#         if row.get('is_night', 0) == 1:
#             rule_score += 0.35  # Increased from 0.25
        
#         # Very late/early hours (2-5 AM)
#         hour = row.get('hour', 12)
#         if 2 <= hour <= 5:
#             rule_score += 0.25  # Increased from 0.15
#         elif hour < 4 or hour > 23:
#             rule_score += 0.20
    
#     return min(rule_score, 0.70)  # Increased cap from 0.50 to 0.70


# def get_hybrid_score(model, features, data_type, row):
#     """
#     Hybrid scoring: Combines AI model with business rules
#     ADJUSTED: More weight on rules for better threat detection
#     """
#     try:
#         # Get AI score
#         anomaly_score = model.decision_function(features)[0]
        
#         # Normalize AI score to 0-1 range
#         # Based on typical range of -0.09 to -0.12
#         ai_score = max(0, min(1, (-0.09 - anomaly_score) / 0.03))
        
#         # Get rule-based score
#         rule_score = calculate_rule_based_score(data_type, row)
        
#         # Combine: 40% AI, 60% rules (increased rule weight)
#         # Rules are more reliable for clear threat indicators
#         combined_score = (ai_score * 0.4) + (rule_score * 0.6)
        
#         # Scale to 0.2-0.9 range
#         risk_score = 0.2 + (combined_score * 0.7)
        
#         return float(risk_score)
        
#     except:
#         # Fallback to rules only
#         return 0.4 + calculate_rule_based_score(data_type, row)

# def preprocess_email_data(df):
#     """Prepare email data"""
#     df = df.copy()
#     df['hour'] = pd.to_datetime(df['date'], errors='coerce').dt.hour
#     df['hour'] = df['hour'].fillna(12)
#     df['is_night'] = df['hour'].apply(lambda h: 1 if is_unusual_hour(h) else 0)
#     df['user_enc'] = safe_encode_column(df['user'])
#     df['pc_enc'] = safe_encode_column(df['pc'])
#     df['to_enc'] = safe_encode_column(df['to'])
#     df['content_length'] = df['content'].astype(str).str.len()
#     df['has_attachment'] = df['attachments'].astype(int)
#     if 'size' not in df.columns:
#         df['size'] = df['content_length']
#     return df


# def preprocess_file_data(df):
#     """Prepare file data"""
#     df = df.copy()
#     df['hour'] = pd.to_datetime(df['date'], errors='coerce').dt.hour
#     df['hour'] = df['hour'].fillna(12)
#     df['is_night'] = df['hour'].apply(lambda h: 1 if is_unusual_hour(h) else 0)
#     df['user_enc'] = safe_encode_column(df['user'])
#     df['pc_enc'] = safe_encode_column(df['pc'])
#     df['file_enc'] = safe_encode_column(df['filename'])
#     df['content_size'] = df['size']
#     return df


# def preprocess_logon_data(df):
#     """Prepare logon data"""
#     df = df.copy()
#     df['is_night'] = df['hour'].apply(lambda h: 1 if is_unusual_hour(h) else 0)
#     df['user_enc'] = safe_encode_column(df['user'])
#     df['pc_enc'] = safe_encode_column(df['pc'])
#     return df


# def get_severity_from_risk(risk_score):
#     """Convert risk score to severity level"""
#     if risk_score >= THRESHOLDS["HIGH"]:
#         return "HIGH"
#     elif risk_score >= THRESHOLDS["MEDIUM"]:
#         return "MEDIUM"
#     elif risk_score >= THRESHOLDS["LOW"]:
#         return "LOW"
#     else:
#         return None


# def generate_explanation(risk_score, data_type, row):
#     """Generate explanation"""
#     reasons = []
#     reasons.append(f"Hybrid AI+Rules detected anomaly (risk: {risk_score:.2f})")
    
#     if data_type == 'email':
#         if row.get('is_night', 0) == 1:
#             reasons.append("Email sent at night")
#         if row.get('has_attachment', 0) == 1:
#             reasons.append("Email contains attachment")
#         if row.get('content_length', 0) > 500:
#             reasons.append("Suspiciously long email content")
    
#     elif data_type == 'file':
#         if row.get('content_size', 0) > 1024 * 1024:
#             reasons.append("Large file accessed")
#         if row.get('is_night', 0) == 1:
#             reasons.append("File accessed at unusual hour")
#         if 'filename' in row and str(row['filename']).lower().endswith('.exe'):
#             reasons.append("Executable file accessed")
    
#     elif data_type == 'logon':
#         if row.get('is_night', 0) == 1:
#             reasons.append("Login at unusual hour")
    
#     return "; ".join(reasons)


# # Rest of your scanner functions (scan_email, scan_file, scan_logon)
# # Just replace get_isolation_forest_score with get_hybrid_score

# def scan_email(path):
#     """Scan email logs using hybrid detection"""
#     try:
#         df = pd.read_csv(path)
#         df = preprocess_email_data(df)
#         results = []

#         for idx, row in df.iterrows():
#             try:
#                 features = np.array([[
#                     row['user_enc'], row['pc_enc'], row['to_enc'],
#                     row['size'], row['content_length'], row['has_attachment'],
#                     row['hour'], row['is_night']
#                 ]])
                
#                 # Use hybrid scoring
#                 risk_score = get_hybrid_score(EMAIL_MODEL, features, 'email', row)
                
#                 severity = get_severity_from_risk(risk_score)
#                 if severity is None:
#                     continue
                
#                 explanation = generate_explanation(risk_score, 'email', row)
#                 action = handle_mitigation(row["user"], severity, risk_score, explanation)

#                 results.append({
#                     "user": row["user"],
#                     "severity": severity,
#                     "risk": risk_score,
#                     "explanation": explanation,
#                     "action": action
#                 })
#             except:
#                 continue

#         return pd.DataFrame(results)
#     except Exception as e:
#         print(f"[ERROR] Failed to scan email file: {e}")
#         return pd.DataFrame()


# def scan_file(path):
#     """Scan file logs using hybrid detection"""
#     try:
#         df = pd.read_csv(path)
#         df = preprocess_file_data(df)
#         results = []

#         for idx, row in df.iterrows():
#             try:
#                 features = np.array([[
#                     row['user_enc'], row['file_enc'], row['pc_enc'],
#                     row['content_size'], row['hour'], row['is_night']
#                 ]])
                
#                 risk_score = get_hybrid_score(FILE_MODEL, features, 'file', row)
                
#                 severity = get_severity_from_risk(risk_score)
#                 if severity is None:
#                     continue
                
#                 explanation = generate_explanation(risk_score, 'file', row)
#                 action = handle_mitigation(row["user"], severity, risk_score, explanation)

#                 results.append({
#                     "user": row["user"],
#                     "severity": severity,
#                     "risk": risk_score,
#                     "explanation": explanation,
#                     "action": action
#                 })
#             except:
#                 continue

#         return pd.DataFrame(results)
#     except Exception as e:
#         print(f"[ERROR] Failed to scan file: {e}")
#         return pd.DataFrame()


# def scan_logon(path):
#     """Scan logon logs using hybrid detection"""
#     try:
#         df = pd.read_csv(path)
#         df = preprocess_logon_data(df)
#         results = []

#         for idx, row in df.iterrows():
#             try:
#                 features = np.array([[
#                     row['user_enc'], row['pc_enc'], row['hour']
#                 ]])
                
#                 risk_score = get_hybrid_score(LOGON_MODEL, features, 'logon', row)
                
#                 severity = get_severity_from_risk(risk_score)
#                 if severity is None:
#                     continue
                
#                 explanation = generate_explanation(risk_score, 'logon', row)
#                 action = handle_mitigation(row["user"], severity, risk_score, explanation)

#                 results.append({
#                     "user": row["user"],
#                     "severity": severity,
#                     "risk": risk_score,
#                     "explanation": explanation,
#                     "action": action
#                 })
#             except:
#                 continue

#         return pd.DataFrame(results)
#     except Exception as e:
#         print(f"[ERROR] Failed to scan logon file: {e}")
#         return pd.DataFrame()


# # ---------------- EXISTING FILES SCANNER ----------------
# def scan_existing_files():
#     """Scan all existing log files in logs/ folder"""
#     all_results = []

#     if not os.path.exists(LOGS_FOLDER):
#         print(f"[WARNING] Logs folder not found: {LOGS_FOLDER}")
#         return pd.DataFrame()

#     for file in os.listdir(LOGS_FOLDER):
#         path = os.path.join(LOGS_FOLDER, file)

#         if file == "email.csv":
#             all_results.append(scan_email(path))
#         elif file == "file.csv":
#             all_results.append(scan_file(path))
#         elif file == "logon.csv":
#             all_results.append(scan_logon(path))

#     if all_results:
#         return pd.concat(all_results, ignore_index=True)

#     return pd.DataFrame()


# # ---------------- REALTIME MONITORING ----------------
# def real_time_monitoring():
#     """Monitor realtime_logs/ folder for new CSV files"""
#     if not os.path.exists(REALTIME_FOLDER):
#         print(f"[ERROR] Realtime folder not found: {REALTIME_FOLDER}")
#         return
    
#     print(f"[INFO] Real-time monitoring started on folder: {REALTIME_FOLDER}")
#     print("[INFO] Press ENTER to stop monitoring...\n")

#     seen_files = set(os.listdir(REALTIME_FOLDER))

#     # Thread to wait for Enter key
#     stop_monitoring = False
#     def wait_for_enter():
#         nonlocal stop_monitoring
#         input()
#         stop_monitoring = True

#     threading.Thread(target=wait_for_enter, daemon=True).start()

#     while not stop_monitoring:
#         current_files = {f for f in os.listdir(REALTIME_FOLDER) if f.endswith(".csv")}
#         new_files = current_files - seen_files

#         for file in new_files:
#             path = os.path.join(REALTIME_FOLDER, file)

#             # Wait until file is fully written
#             last_size = -1
#             while True:
#                 try:
#                     size = os.path.getsize(path)
#                     if size == last_size:
#                         break
#                     last_size = size
#                     t.sleep(0.5)
#                 except:
#                     break

#             # Color codes
#             cyan = '\033[96m'
#             yellow = '\033[93m'
#             reset = '\033[0m'
            
#             print(f"{cyan}[NEW LOG DETECTED]{reset} {yellow}{path}{reset}")

#             # Scan based on file type
#             if "email" in file.lower():
#                 df = scan_email(path)
#             elif "file" in file.lower():
#                 df = scan_file(path)
#             elif "logon" in file.lower():
#                 df = scan_logon(path)
#             else:
#                 continue

#             if not df.empty:
#                 # Hash all users in the DataFrame for privacy
#                 df['user'] = df['user'].apply(store_mapping)

#                 # Print alerts with hashed usernames and colors
#                 for _, row in df.iterrows():
#                     # Determine color based on severity
#                     if row['severity'] == 'HIGH':
#                         severity_color = '\033[91m'  # Bright Red
#                         emoji = '🔴'
#                     elif row['severity'] == 'MEDIUM':
#                         severity_color = '\033[93m'  # Bright Yellow
#                         emoji = '🟡'
#                     else:
#                         severity_color = '\033[92m'  # Bright Green
#                         emoji = '🟢'
                    
#                     reset_color = '\033[0m'
#                     cyan = '\033[96m'
#                     white = '\033[97m'
#                     green = '\033[92m'
#                     red = '\033[91m'
                    
#                     print(f"{severity_color}{emoji} ALERT | User: {white}{row['user']}{severity_color} | Severity: {row['severity']}{reset_color}")
#                     print(f"{cyan}   Risk Score: {white}{row['risk']:.2f}{reset_color}")
#                     print(f"{cyan}   Reason: {white}{row['explanation']}{reset_color}")
#                     print(f"{cyan}   Action taken: {green if row['action'] == 'Logged' else red}{row['action']}{reset_color}\n")
#             else:
#                 green = '\033[92m'
#                 reset = '\033[0m'
#                 print(f"{green}[INFO] No anomalies detected.{reset}\n")

#         seen_files = current_files
#         t.sleep(1)

#     print("\n[INFO] Monitoring stopped.")


#lof mode.........................................................
# hybrid_detector.py - Combines AI with rule-based detection
import os
import pandas as pd
import threading
import numpy as np
import joblib
import warnings
from mitigation import handle_mitigation
import time as t
from mapping_manager import store_mapping

warnings.filterwarnings('ignore')

LOGS_FOLDER = "logs"
REALTIME_FOLDER = "realtime_logs"

# ---------------- LOAD AI MODELS ----------------
print("[INFO] Loading AI models...")
try:
    EMAIL_MODEL = joblib.load("models/email_model.pkl")          # IsolationForest
    FILE_MODEL  = joblib.load("models/file_model.pkl")           # IsolationForest

    # LOGON uses LOF + encoders (stable mapping)
    LOGON_MODEL = joblib.load("models/logon_lof_model.pkl")      # LocalOutlierFactor (novelty=True)
    LOGON_ENC   = joblib.load("models/logon_encoders.pkl")
    LOGON_USER_CATS = LOGON_ENC["user_categories"]
    LOGON_PC_CATS   = LOGON_ENC["pc_categories"]

    # Training-based threshold (10th percentile) saved during LOF training
    LOF_DECISION_THRESHOLD = float(LOGON_ENC.get("lof_threshold", 0.0))

    print(f"[INFO] LOF threshold loaded: {LOF_DECISION_THRESHOLD}")
    print("[INFO] ✓ All AI models loaded successfully\n")
except Exception as e:
    print(f"[ERROR] Failed to load models: {e}")
    raise

# Severity thresholds
THRESHOLDS = {
    "HIGH": 0.62,
    "MEDIUM": 0.50,
    "LOW": 0.38
}

# NEW: For logon, prevent “AI-only” low alerts (0.48 spam)
# If AI flags anomaly but no rule evidence, we suppress it.
SUPPRESS_LOGON_AI_ONLY = True


def is_unusual_hour(hour: int) -> bool:
    return hour < 6 or hour > 22


def safe_encode_column(series, default_value=0):
    """
    Per-file encoding (NOT stable across runs).
    Used for email/file demo. Logon uses stable encoders.
    """
    try:
        unique_values = series.astype(str).unique()
        mapping = {val: idx for idx, val in enumerate(unique_values)}
        return series.astype(str).map(mapping).fillna(default_value).astype(int)
    except Exception:
        return pd.Series([default_value] * len(series))


def calculate_rule_based_score(data_type, row):
    """Calculate risk score using business rules (aggressive scoring)"""
    rule_score = 0.0

    if data_type == 'email':
        if row.get('is_night', 0) == 1:
            rule_score += 0.25
        if row.get('size', 0) > 10000:
            rule_score += 0.15
        if row.get('has_attachment', 0) == 1:
            rule_score += 0.15
        if row.get('content_length', 0) > 1000:
            rule_score += 0.15
        to_field = str(row.get('to', ''))
        if 'gmail' in to_field or 'yahoo' in to_field or 'external' in to_field:
            rule_score += 0.20

    elif data_type == 'file':
        if row.get('is_night', 0) == 1:
            rule_score += 0.30
        if row.get('content_size', 0) > 1024 * 1024:
            rule_score += 0.25
        if 'filename' in row and str(row['filename']).lower().endswith('.exe'):
            rule_score += 0.30
        if 'filename' in row:
            fname = str(row['filename']).lower()
            if fname.endswith(('.sql', '.db', '.mdb', '.accdb')):
                rule_score += 0.25

    elif data_type == 'logon':
        if row.get('is_night', 0) == 1:
            rule_score += 0.35
        hour = int(row.get('hour', 12))
        if 2 <= hour <= 5:
            rule_score += 0.25
        elif hour < 4 or hour > 23:
            rule_score += 0.20

        # Optional: unseen identities are risky (enable if you want)
        # if row.get("user_enc", 0) == -1 or row.get("pc_enc", 0) == -1:
        #     rule_score += 0.25

    return min(rule_score, 0.70)


def get_hybrid_score(model, features, data_type, row):
    """
    Hybrid scoring: AI model + business rules

    Email/File:
      - IsolationForest decision_function normalization (kept same)

    Logon:
      - LOF decision_function compared to training threshold
      - NEW: suppress AI-only low alerts (prevents constant 0.48)
    """
    try:
        rule_score = calculate_rule_based_score(data_type, row)

        if data_type == "logon":
            # LOF: higher = more normal, lower = more anomalous
            s = float(model.decision_function(features)[0])

            # AI anomaly flag using training-based threshold
            ai_flag = 1.0 if s <= LOF_DECISION_THRESHOLD else 0.0

            # NEW: prevent “AI-only LOW spam”
            # If AI says anomaly but rules give 0 evidence => don't alert
            if SUPPRESS_LOGON_AI_ONLY and ai_flag == 1.0 and rule_score == 0.0:
                return 0.10  # below LOW threshold => no alert

            combined_score = (ai_flag * 0.4) + (rule_score * 0.6)
            risk_score = 0.2 + (combined_score * 0.7)
            return float(risk_score)

        # Email/File IsolationForest path
        anomaly_score = float(model.decision_function(features)[0])
        ai_score = max(0.0, min(1.0, (-0.09 - anomaly_score) / 0.03))

        combined_score = (ai_score * 0.4) + (rule_score * 0.6)
        risk_score = 0.2 + (combined_score * 0.7)
        return float(risk_score)

    except Exception:
        return 0.4 + calculate_rule_based_score(data_type, row)


def preprocess_email_data(df):
    df = df.copy()

    # Time features
    df['hour'] = pd.to_datetime(df.get('date'), errors='coerce').dt.hour
    df['hour'] = df['hour'].fillna(12).astype(int)
    df['is_night'] = df['hour'].apply(lambda h: 1 if is_unusual_hour(int(h)) else 0)

    # Encodings (demo / per-file)
    df['user_enc'] = safe_encode_column(df.get('user', pd.Series(["unknown"] * len(df))))
    df['pc_enc']   = safe_encode_column(df.get('pc', pd.Series(["unknown"] * len(df))))
    df['to_enc']   = safe_encode_column(df.get('to', pd.Series(["unknown"] * len(df))))

    # Content length
    df['content_length'] = df.get('content', pd.Series([""] * len(df))).astype(str).str.len()

    # FIXED attachment handling
    if 'attachments' in df.columns:
        a = df['attachments']
        df['has_attachment'] = (
            a.notna() &
            (a.astype(str).str.strip() != '') &
            (~a.astype(str).str.strip().isin(['0', '0.0', 'none', 'nan', 'null']))
        ).astype(int)
    else:
        df['has_attachment'] = 0

    # Size handling
    if 'size' not in df.columns:
        df['size'] = df['content_length']
    else:
        df['size'] = pd.to_numeric(df['size'], errors='coerce') \
                        .fillna(df['content_length']) \
                        .astype(int)

    return df




def preprocess_file_data(df):
    df = df.copy()

    df['hour'] = pd.to_datetime(df.get('date'), errors='coerce').dt.hour
    df['hour'] = df['hour'].fillna(12).astype(int)
    df['is_night'] = df['hour'].apply(lambda h: 1 if is_unusual_hour(int(h)) else 0)

    df['user_enc'] = safe_encode_column(df.get('user', pd.Series(["unknown"] * len(df))))
    df['pc_enc']   = safe_encode_column(df.get('pc', pd.Series(["unknown"] * len(df))))
    df['file_enc'] = safe_encode_column(df.get('filename', pd.Series(["unknown"] * len(df))))

    if 'size' in df.columns:
        df['content_size'] = pd.to_numeric(df['size'], errors='coerce')
    elif 'content' in df.columns:
        df['content_size'] = df['content'].astype(str).str.len()
    else:
        df['content_size'] = 0

    df['content_size'] = df['content_size'].fillna(0).astype(int)
    return df


def preprocess_logon_data(df):
    """Prepare logon data (LOF + stable encoders)"""
    df = df.copy()

    if "date" in df.columns:
        df['hour'] = pd.to_datetime(df.get('date'), errors='coerce').dt.hour
    elif "hour" in df.columns:
        df['hour'] = pd.to_numeric(df.get('hour'), errors='coerce')
    else:
        df['hour'] = np.nan

    df['hour'] = df['hour'].fillna(12).astype(int)
    df['is_night'] = df['hour'].apply(lambda h: 1 if is_unusual_hour(int(h)) else 0)

    # Stable encoders from training (unseen -> -1)
    df['user_enc'] = pd.Categorical(df.get('user', "").astype(str), categories=LOGON_USER_CATS).codes
    df['pc_enc']   = pd.Categorical(df.get('pc', "").astype(str), categories=LOGON_PC_CATS).codes

    return df


def get_severity_from_risk(risk_score):
    if risk_score >= THRESHOLDS["HIGH"]:
        return "HIGH"
    elif risk_score >= THRESHOLDS["MEDIUM"]:
        return "MEDIUM"
    elif risk_score >= THRESHOLDS["LOW"]:
        return "LOW"
    else:
        return None


def generate_explanation(risk_score, data_type, row):
    reasons = [f"Hybrid AI+Rules detected anomaly (risk: {risk_score:.2f})"]

    if data_type == 'email':
        if row.get('is_night', 0) == 1:
            reasons.append("Email sent at night")
        if row.get('has_attachment', 0) == 1:
            reasons.append("Email contains attachment")
        if row.get('content_length', 0) > 500:
            reasons.append("Suspiciously long email content")

    elif data_type == 'file':
        if row.get('content_size', 0) > 1024 * 1024:
            reasons.append("Large file accessed")
        if row.get('is_night', 0) == 1:
            reasons.append("File accessed at unusual hour")
        if 'filename' in row and str(row['filename']).lower().endswith('.exe'):
            reasons.append("Executable file accessed")

    elif data_type == 'logon':
        if row.get('is_night', 0) == 1:
            reasons.append("Login at unusual hour")
        # Optional extra evidence
        # if row.get("user_enc", 0) == -1:
        #     reasons.append("Unseen user (not in training)")
        # if row.get("pc_enc", 0) == -1:
        #     reasons.append("Unseen PC (not in training)")

    return "; ".join(reasons)


# ---------------- SCANNERS ----------------
def scan_email(path):
    try:
        df = pd.read_csv(path)
        df = preprocess_email_data(df)
        results = []

        for _, row in df.iterrows():
            try:
                features = np.array([[
                    row['user_enc'], row['pc_enc'], row['to_enc'],
                    row['size'], row['content_length'], row['has_attachment'],
                    row['hour'], row['is_night']
                ]], dtype=np.float32)

                risk_score = get_hybrid_score(EMAIL_MODEL, features, 'email', row)
                severity = get_severity_from_risk(risk_score)
                if severity is None:
                    continue

                explanation = generate_explanation(risk_score, 'email', row)
                action = handle_mitigation(row.get("user", "unknown"), severity, risk_score, explanation)

                results.append({
                    "user": row.get("user", "unknown"),
                    "severity": severity,
                    "risk": risk_score,
                    "explanation": explanation,
                    "action": action
                })
            except Exception:
                continue

        return pd.DataFrame(results)
    except Exception as e:
        print(f"[ERROR] Failed to scan email file: {e}")
        return pd.DataFrame()


def scan_file(path):
    try:
        df = pd.read_csv(path)
        df = preprocess_file_data(df)
        results = []

        for _, row in df.iterrows():
            try:
                features = np.array([[
                    row['user_enc'], row['file_enc'], row['pc_enc'],
                    row['content_size'], row['hour'], row['is_night']
                ]], dtype=np.float32)

                risk_score = get_hybrid_score(FILE_MODEL, features, 'file', row)
                severity = get_severity_from_risk(risk_score)
                if severity is None:
                    continue

                explanation = generate_explanation(risk_score, 'file', row)
                action = handle_mitigation(row.get("user", "unknown"), severity, risk_score, explanation)

                results.append({
                    "user": row.get("user", "unknown"),
                    "severity": severity,
                    "risk": risk_score,
                    "explanation": explanation,
                    "action": action
                })
            except Exception:
                continue

        return pd.DataFrame(results)
    except Exception as e:
        print(f"[ERROR] Failed to scan file: {e}")
        return pd.DataFrame()


def scan_logon(path):
    try:
        df = pd.read_csv(path)
        df = preprocess_logon_data(df)
        results = []

        for _, row in df.iterrows():
            try:
                features = np.array([[
                    row['user_enc'], row['pc_enc'], row['hour']
                ]], dtype=np.float32)

                risk_score = get_hybrid_score(LOGON_MODEL, features, 'logon', row)
                severity = get_severity_from_risk(risk_score)
                if severity is None:
                    continue

                explanation = generate_explanation(risk_score, 'logon', row)
                action = handle_mitigation(row.get("user", "unknown"), severity, risk_score, explanation)

                results.append({
                    "user": row.get("user", "unknown"),
                    "severity": severity,
                    "risk": risk_score,
                    "explanation": explanation,
                    "action": action
                })
            except Exception:
                continue

        return pd.DataFrame(results)
    except Exception as e:
        print(f"[ERROR] Failed to scan logon file: {e}")
        return pd.DataFrame()


# ---------------- EXISTING FILES SCANNER ----------------
def scan_existing_files():
    all_results = []

    if not os.path.exists(LOGS_FOLDER):
        print(f"[WARNING] Logs folder not found: {LOGS_FOLDER}")
        return pd.DataFrame()

    for file in os.listdir(LOGS_FOLDER):
        path = os.path.join(LOGS_FOLDER, file)

        if file == "email.csv":
            all_results.append(scan_email(path))
        elif file == "file.csv":
            all_results.append(scan_file(path))
        elif file == "logon.csv":
            all_results.append(scan_logon(path))

    if all_results:
        return pd.concat(all_results, ignore_index=True)

    return pd.DataFrame()


# ---------------- REALTIME MONITORING ----------------
def real_time_monitoring():
    if not os.path.exists(REALTIME_FOLDER):
        print(f"[ERROR] Realtime folder not found: {REALTIME_FOLDER}")
        return

    print(f"[INFO] Real-time monitoring started on folder: {REALTIME_FOLDER}")
    print("[INFO] Press ENTER to stop monitoring...\n")

    seen_files = set(os.listdir(REALTIME_FOLDER))
    stop_monitoring = False

    def wait_for_enter():
        nonlocal stop_monitoring
        input()
        stop_monitoring = True

    threading.Thread(target=wait_for_enter, daemon=True).start()

    while not stop_monitoring:
        current_files = {f for f in os.listdir(REALTIME_FOLDER) if f.endswith(".csv")}
        new_files = current_files - seen_files

        for file in new_files:
            path = os.path.join(REALTIME_FOLDER, file)

            # Wait until file is fully written
            last_size = -1
            while True:
                try:
                    size = os.path.getsize(path)
                    if size == last_size:
                        break
                    last_size = size
                    t.sleep(0.5)
                except Exception:
                    break

            cyan = '\033[96m'
            yellow = '\033[93m'
            reset = '\033[0m'
            print(f"{cyan}[NEW LOG DETECTED]{reset} {yellow}{path}{reset}")

            if "email" in file.lower():
                df = scan_email(path)
            elif "file" in file.lower():
                df = scan_file(path)
            elif "logon" in file.lower():
                df = scan_logon(path)
            else:
                continue

            if not df.empty:
                df['user'] = df['user'].apply(store_mapping)

                for _, row in df.iterrows():
                    if row['severity'] == 'HIGH':
                        severity_color = '\033[91m'
                        emoji = '🔴'
                    elif row['severity'] == 'MEDIUM':
                        severity_color = '\033[93m'
                        emoji = '🟡'
                    else:
                        severity_color = '\033[92m'
                        emoji = '🟢'

                    reset_color = '\033[0m'
                    cyan = '\033[96m'
                    white = '\033[97m'
                    green = '\033[92m'
                    red = '\033[91m'

                    print(f"{severity_color}{emoji} ALERT | User: {white}{row['user']}{severity_color} | Severity: {row['severity']}{reset_color}")
                    print(f"{cyan}   Risk Score: {white}{row['risk']:.2f}{reset_color}")
                    print(f"{cyan}   Reason: {white}{row['explanation']}{reset_color}")
                    print(f"{cyan}   Action taken: {green if row['action'] == 'Logged' else red}{row['action']}{reset_color}\n")
            else:
                green = '\033[92m'
                reset = '\033[0m'
                print(f"{green}[INFO] No anomalies detected.{reset}\n")

        seen_files = current_files
        t.sleep(1)

    print("\n[INFO] Monitoring stopped.")
